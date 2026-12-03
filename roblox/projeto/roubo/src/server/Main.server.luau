--!strict
-- Heist of the Wild / Roubo Selvagem: pegue ovos no centro, leve para a base, ROUBE dos outros.
-- Diferença: quem é roubado pode pegar o ladrão em flagrante e, se não conseguir, recebe um ovo reservado igual (seguro).
local Players = game:GetService("Players")
local Construir = require(script.Parent:WaitForChild("Construir"))
local RS = game:GetService("ReplicatedStorage")
local DSS = game:GetService("DataStoreService")

local Agir = Instance.new("RemoteEvent")
Agir.Name = "Agir"
Agir.Parent = RS
local Melhorar = Instance.new("RemoteEvent")
Melhorar.Name = "Melhorar"
Melhorar.Parent = RS
local Estado = Instance.new("RemoteEvent")
Estado.Name = "Estado"
Estado.Parent = RS
local Aviso = Instance.new("RemoteEvent")
Aviso.Name = "Aviso"
Aviso.Parent = RS

local okStore, Store = pcall(function()
	return DSS:GetDataStore("roubo_v1")
end)

-- salvamento seguro (regras da skill roblox-datastores): UpdateAsync com até 3 tentativas
local function gravar(store: any, chave: string, valor: any)
	for tentativa = 1, 3 do
		local ok = pcall(function()
			store:UpdateAsync(chave, function()
				return valor
			end)
		end)
		if ok then
			return
		end
		task.wait(2 ^ tentativa + math.random())
	end
	error("falha ao salvar " .. chave)
end

local RAROS = {
	{ nome = "Common", renda = 1, cor = Color3.fromRGB(235, 235, 235), peso = 60 },
	{ nome = "Rare", renda = 6, cor = Color3.fromRGB(80, 160, 255), peso = 25 },
	{ nome = "Epic", renda = 30, cor = Color3.fromRGB(170, 90, 230), peso = 11 },
	{ nome = "Legendary", renda = 200, cor = Color3.fromRGB(255, 200, 60), peso = 4 },
}
type Dados = { moedas: number, vel: number, ovos: { number } }
local dados: { [Player]: Dados } = {}

-- loja: multiplicador (VIP, turbo, boost do servidor) e entrada de moedas compradas
local function mult(plr: Player): number
	local m = (plr:GetAttribute("MultVip") :: number?) or 1
	if os.time() < ((plr:GetAttribute("TurboAte") :: number?) or 0) then
		m *= 2
	end
	if os.time() < ((workspace:GetAttribute("BoostServidorAte") :: number?) or 0) then
		m *= 2
	end
	return m
end
local DarMoedas = Instance.new("BindableEvent")
DarMoedas.Name = "DarMoedas"
DarMoedas.Parent = game:GetService("ServerScriptService")
DarMoedas.Event:Connect(function(plr: Player, valor: number)
	local d = dados[plr]
	if d then
		d.moedas += math.floor(valor)
	end
end)
local bases: { [Player]: Part } = {}
local carregando: { [Player]: { raro: number, dono: Player?, parte: Part } } = {}
local escudo: { [Player]: number } = {}
local vagas: { Player? } = table.create(8)
local rng = Random.new()
local MAX_OVOS, ALCANCE = 12, 10

local chao = Instance.new("Part")
chao.Anchored = true
chao.Size = Vector3.new(420, 4, 420)
chao.Position = Vector3.new(0, -2, 0)
chao.Material = Enum.Material.Grass
chao.Color = Color3.fromRGB(96, 150, 84)
chao.Parent = workspace
local sp = Instance.new("SpawnLocation")
sp.Anchored, sp.CanCollide = true, false
sp.Transparency = 1
sp.Size = Vector3.new(8, 1, 8)
sp.Position = Vector3.new(0, 0.5, 30)
sp.Parent = workspace
local selvagens = Instance.new("Folder")
selvagens.Name = "OvosSelvagens"
selvagens.Parent = workspace

local function sortear(): number
	local r, soma = rng:NextNumber(0, 100), 0
	for i, x in RAROS do
		soma += x.peso
		if r <= soma then
			return i
		end
	end
	return 1
end

local function ovo(raro: number, pos: Vector3): Part
	local p = Instance.new("Part")
	p.Shape = Enum.PartType.Ball
	p.Size = Vector3.new(2.4, 3, 2.4)
	p.Color = RAROS[raro].cor
	p.Material = Enum.Material.SmoothPlastic
	p.Anchored, p.CanCollide = true, false
	p.Position = pos
	p:SetAttribute("Raro", raro)
	return p
end

local function soltarSelvagem(raro: number?, reservado: Player?)
	local ang, d = rng:NextNumber(0, math.pi * 2), rng:NextNumber(0, 28)
	local p = ovo(raro or sortear(), Vector3.new(math.cos(ang) * d, 1.6, math.sin(ang) * d))
	if reservado then -- seguro: só a vítima pega, por 90 segundos
		p:SetAttribute("Reservado", reservado.UserId)
		p.Material = Enum.Material.Neon
		task.delay(90, function()
			if p.Parent then
				p:SetAttribute("Reservado", nil)
				p.Material = Enum.Material.SmoothPlastic
			end
		end)
	end
	p.Parent = selvagens
end
for _ = 1, 10 do
	soltarSelvagem()
end

local function custoVel(d: Dados): number
	return math.floor(40 * 1.5 ^ d.vel)
end
local function renda(d: Dados): number
	local r = 0
	for _, x in d.ovos do
		r += RAROS[x].renda
	end
	return r
end
local function enviar(plr: Player)
	local d = dados[plr]
	if d then
		local c = carregando[plr]
		Estado:FireClient(plr, {
			moedas = d.moedas,
			renda = renda(d),
			ovos = #d.ovos,
			max = MAX_OVOS,
			vel = d.vel,
			custo = custoVel(d),
			carga = c and RAROS[c.raro].nome or "",
			escudo = math.max(0, (escudo[plr] or 0) - os.time()),
		})
	end
end

local function redesenhar(plr: Player)
	local base, d = bases[plr], dados[plr]
	if not base or not d then
		return
	end
	for _, c in base:GetChildren() do
		if c.Name == "Ovo" then
			c:Destroy()
		end
	end
	for i, raro in d.ovos do
		local p = ovo(raro, base.Position + Vector3.new(-13 + ((i - 1) % 6) * 5.2, 2.4, -4 + ((i - 1) // 6) * 8))
		p.Name = "Ovo"
		p:SetAttribute("Indice", i)
		p.Parent = base
	end
	base.Color = if (escudo[plr] or 0) > os.time() then Color3.fromRGB(120, 200, 255) else Color3.fromRGB(190, 170, 130)
end

local function aplicarVel(plr: Player)
	local h = plr.Character and plr.Character:FindFirstChildOfClass("Humanoid")
	if h and dados[plr] then
		h.WalkSpeed = (16 + dados[plr].vel * 1.5) * (if carregando[plr] then 0.85 else 1) -- carregar ovo deixa mais lento
	end
end

local function largar(plr: Player)
	local c = carregando[plr]
	if c then
		c.parte:Destroy()
		carregando[plr] = nil
		aplicarVel(plr)
	end
end

local function pegar(plr: Player, raro: number, dono: Player?)
	local raiz = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not raiz then
		return
	end
	local p = ovo(raro, raiz.Position + Vector3.new(0, 5, 0))
	p.Anchored, p.Massless = false, true
	local w = Instance.new("WeldConstraint")
	w.Part0, w.Part1 = raiz, p
	w.Parent = p
	p.Parent = plr.Character
	carregando[plr] = { raro = raro, dono = dono, parte = p }
	aplicarVel(plr)
end

-- um botão só: o servidor decide o que a ação significa pelo lugar onde o jogador está
Agir.OnServerEvent:Connect(function(plr)
	local d = dados[plr]
	local raiz = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not d or not raiz then
		return
	end
	local c = carregando[plr]
	-- 1) flagrante: tocar em quem carrega um ovo roubado devolve o ovo ao dono
	for outro, co in carregando do
		local ro = outro.Character and outro.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		if outro ~= plr and co.dono and ro and (ro.Position - raiz.Position).Magnitude < ALCANCE then
			local dono = co.dono
			local dd = dados[dono]
			largar(outro)
			if dd and #dd.ovos < MAX_OVOS then
				table.insert(dd.ovos, co.raro)
				redesenhar(dono)
				enviar(dono)
			end
			d.moedas += 25 -- prêmio de quem pegou o ladrão
			Aviso:FireAllClients("flagrante", plr.DisplayName, outro.DisplayName)
			enviar(plr)
			enviar(outro)
			return
		end
	end
	if c then -- 2) entregar na própria base
		if (raiz.Position - bases[plr].Position).Magnitude < 26 and #d.ovos < MAX_OVOS then
			table.insert(d.ovos, c.raro)
			local dono = c.dono
			largar(plr)
			redesenhar(plr)
			if dono and dados[dono] then -- 3) seguro da vítima: ovo igual, reservado para ela
				soltarSelvagem(c.raro, dono)
				Aviso:FireClient(dono, "seguro", plr.DisplayName, "")
			end
		end
	else
		for outro, base in bases do -- 4) roubar da base de outro jogador
			if
				outro ~= plr
				and (raiz.Position - base.Position).Magnitude < 26
				and (escudo[outro] or 0) <= os.time()
			then
				local od = dados[outro]
				if od and #od.ovos > 0 then
					local i = rng:NextInteger(1, #od.ovos)
					local raro = table.remove(od.ovos, i) :: number
					escudo[outro] = os.time() + 45 -- depois de roubada, a base fica protegida
					redesenhar(outro)
					pegar(plr, raro, outro)
					Aviso:FireClient(outro, "roubado", plr.DisplayName, "")
					enviar(outro)
					enviar(plr)
					return
				end
			end
		end
		for _, s in selvagens:GetChildren() do -- 5) pegar ovo selvagem no centro
			local res = s:GetAttribute("Reservado")
			if
				s:IsA("BasePart")
				and (s.Position - raiz.Position).Magnitude < ALCANCE
				and (res == nil or res == plr.UserId)
			then
				local raro = s:GetAttribute("Raro") :: number
				s:Destroy()
				pegar(plr, raro, nil)
				task.delay(8, soltarSelvagem)
				break
			end
		end
	end
	enviar(plr)
end)

Melhorar.OnServerEvent:Connect(function(plr)
	local d = dados[plr]
	if d and d.moedas >= custoVel(d) then
		d.moedas -= custoVel(d)
		d.vel += 1
		aplicarVel(plr)
		enviar(plr)
	end
end)

local function salvar(plr: Player)
	local d = dados[plr]
	if d and okStore then
		if not plr:GetAttribute("SemSave_" .. script.Name) then
			pcall(function()
				gravar(Store, "u" .. plr.UserId, d)
			end)
		end
	end
end

Players.PlayerAdded:Connect(function(plr)
	local d: Dados = { moedas = 0, vel = 0, ovos = { 1 } }
	if okStore then
		local okCarga = pcall(function()
			local v = Store:GetAsync("u" .. plr.UserId)
			if type(v) == "table" and type(v.ovos) == "table" then
				d.moedas, d.vel = tonumber(v.moedas) or 0, tonumber(v.vel) or 0
				d.ovos = {}
				for _, x in v.ovos do
					if type(x) == "number" and RAROS[x] and #d.ovos < MAX_OVOS then
						table.insert(d.ovos, x)
					end
				end
			end
		end)
		if not okCarga then
			plr:SetAttribute("SemSave_" .. script.Name, true) -- não salvar por cima do que não carregou
		end
	end
	dados[plr] = d
	local idx = 1
	for i = 1, 8 do
		if vagas[i] == nil then
			idx = i
			break
		end
	end
	vagas[idx] = plr
	local ang = (idx - 1) / 8 * math.pi * 2
	local base = Instance.new("Part")
	base.Name = "Base_" .. plr.UserId
	base.Anchored = true
	base.Size = Vector3.new(36, 1, 24)
	base.Position = Vector3.new(math.cos(ang) * 150, 0.5, math.sin(ang) * 150)
	base.Material = Enum.Material.WoodPlanks
	base:SetAttribute("Vaga", idx)
	base.Parent = workspace
	Construir.animar(base, 0.8)
	bases[plr] = base
	escudo[plr] = os.time() + 60 -- quem acabou de entrar começa protegido
	redesenhar(plr)
	plr.CharacterAdded:Connect(function(ch)
		carregando[plr] = nil
		task.wait(0.3)
		ch:PivotTo(CFrame.new(base.Position + Vector3.new(0, 5, 0)))
		aplicarVel(plr)
	end)
	enviar(plr)
end)
Players.PlayerRemoving:Connect(function(plr)
	local c = carregando[plr]
	if c and c.dono and dados[c.dono] then -- ladrão saiu do jogo: o ovo volta para o dono
		table.insert(dados[c.dono].ovos, c.raro)
		redesenhar(c.dono)
	end
	salvar(plr)
	if bases[plr] then
		vagas[bases[plr]:GetAttribute("Vaga")] = nil
		bases[plr]:Destroy()
	end
	dados[plr], bases[plr], carregando[plr], escudo[plr] = nil, nil, nil, nil
end)
game:BindToClose(function()
	for _, p in Players:GetPlayers() do
		salvar(p)
	end
end)

local t = 0
while true do
	task.wait(1)
	t += 1
	for plr, d in dados do
		d.moedas += math.floor(renda(d) * mult(plr))
		if t % 5 == 0 then
			redesenhar(plr) -- atualiza a cor do escudo
		end
		enviar(plr)
		if t % 60 == 0 then
			task.spawn(salvar, plr)
		end
	end
end

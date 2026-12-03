--!strict
-- Little Legends / Pequenas Lendas: adote um filhote de lenda, cuide e ele cresce. Raridade vem de cuidado e tempo, não de sorteio.
-- Núcleo: adotar, alimentar, brincar, crescer, pet seguindo o dono. Troca segura entra na próxima versão.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local DSS = game:GetService("DataStoreService")

local Pedido = Instance.new("RemoteFunction")
Pedido.Name = "Pedido"
Pedido.Parent = RS
local Estado = Instance.new("RemoteEvent")
Estado.Name = "Estado"
Estado.Parent = RS

local okStore, Store = pcall(function()
	return DSS:GetDataStore("lendas_pets_v1")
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

local ESPECIES = {
	{ id = "boto", en = "Baby Boto", pt = "Botinho", cor = Color3.fromRGB(255, 160, 190), custo = 0 },
	{ id = "curupira", en = "Little Curupira", pt = "Curupirinha", cor = Color3.fromRGB(230, 90, 30), custo = 300 },
	{ id = "dragao", en = "Tiny Dragon", pt = "Dragãozinho", cor = Color3.fromRGB(90, 190, 110), custo = 2500 },
	{ id = "kitsune", en = "Kitsune Kit", pt = "Kitsune Bebê", cor = Color3.fromRGB(255, 210, 120), custo = 20000 },
	{ id = "fenix", en = "Phoenix Chick", pt = "Fênix Filhote", cor = Color3.fromRGB(255, 110, 60), custo = 150000 },
}
local FASES = { "Newborn", "Junior", "Teen", "Adult", "Legend", "Mythic" } -- depois disso continua por nível, sem teto
type Pet = { id: string, xp: number, fome: number, alegria: number }
type Dados = { moedas: number, pets: { Pet }, ativo: number }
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
local modelos: { [Player]: Part } = {}
local porId = {}
for _, e in ESPECIES do
	porId[e.id] = e
end

local chao = Instance.new("Part")
chao.Anchored = true
chao.Size = Vector3.new(400, 4, 400)
chao.Position = Vector3.new(0, -2, 0)
chao.Material = Enum.Material.Grass
chao.Color = Color3.fromRGB(120, 190, 120)
chao.Parent = workspace

local function nivel(p: Pet): number
	return math.floor(math.sqrt(p.xp / 60)) + 1
end

local function enviar(plr: Player)
	local d = dados[plr]
	if d then
		local lista = {}
		for i, p in d.pets do
			local n = nivel(p)
			lista[i] = {
				id = p.id,
				nivel = n,
				fase = FASES[math.min((n - 1) // 5 + 1, #FASES)],
				fome = p.fome,
				alegria = p.alegria,
			}
		end
		Estado:FireClient(plr, { moedas = d.moedas, pets = lista, ativo = d.ativo })
	end
end

local function vestir(plr: Player)
	local d = dados[plr]
	local raiz = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if modelos[plr] then
		modelos[plr]:Destroy()
		modelos[plr] = nil
	end
	local p = d and d.pets[d.ativo]
	if not raiz or not p then
		return
	end
	local m = Instance.new("Part")
	m.Shape = Enum.PartType.Ball
	m.Size = Vector3.one * math.min(1.6 + nivel(p) * 0.12, 6) -- cresce com o nível
	m.Color = porId[p.id].cor
	m.Material = Enum.Material.SmoothPlastic
	m.CanCollide = false
	m.Position = raiz.Position + Vector3.new(4, 0, 3)
	local ap = Instance.new("AlignPosition") -- segue o dono flutuando ao lado
	local a0 = Instance.new("Attachment")
	a0.Parent = m
	local a1 = Instance.new("Attachment")
	a1.Position = Vector3.new(4, 1, 3)
	a1.Parent = raiz
	ap.Attachment0, ap.Attachment1 = a0, a1
	ap.MaxForce = 1e5
	ap.Responsiveness = 18
	ap.Parent = m
	m.Parent = workspace
	m.Name = "Pet_" .. plr.UserId
	m:SetNetworkOwner(nil)
	modelos[plr] = m
end

local salvar: (Player) -> ()
-- ganchos para os scripts de troca e de fala
local SSS = game:GetService("ServerScriptService")
local Cuidou = Instance.new("BindableEvent")
Cuidou.Name = "Cuidou"
Cuidou.Parent = SSS
local Ativo = Instance.new("BindableFunction") -- devolve { id, nivel } do pet ativo
Ativo.Name = "PetAtivo"
Ativo.Parent = SSS
Ativo.OnInvoke = function(plr: Player): any
	local d = dados[plr]
	local p = d and d.pets[d.ativo]
	return if p then { id = p.id, nivel = nivel(p) } else nil
end
local Trocar = Instance.new("BindableFunction") -- troca os pets ativos de dois jogadores
Trocar.Name = "TrocarPets"
Trocar.Parent = SSS
Trocar.OnInvoke = function(a: Player, b: Player): boolean
	local da, db = dados[a], dados[b]
	if not da or not db or not da.pets[da.ativo] or not db.pets[db.ativo] then
		return false
	end
	da.pets[da.ativo], db.pets[db.ativo] = db.pets[db.ativo], da.pets[da.ativo]
	vestir(a)
	vestir(b)
	enviar(a)
	enviar(b)
	task.spawn(salvar, a)
	task.spawn(salvar, b)
	return true
end

Pedido.OnServerInvoke = function(plr: Player, tipo: any, arg: any): any
	local d = dados[plr]
	if not d then
		return false
	end
	local p = d.pets[d.ativo]
	if tipo == "adotar" and type(arg) == "string" and porId[arg] then
		local e = porId[arg]
		if d.moedas >= e.custo and #d.pets < 30 then
			d.moedas -= e.custo
			table.insert(d.pets, { id = arg, xp = 0, fome = 80, alegria = 80 })
			d.ativo = #d.pets
			vestir(plr)
		end
	elseif tipo == "alimentar" and p then
		p.fome = math.min(100, p.fome + 35)
		Cuidou:Fire(plr, "food")
		p.xp += 6
	elseif tipo == "brincar" and p then
		p.alegria = math.min(100, p.alegria + 35)
		Cuidou:Fire(plr, "play")
		p.xp += 6
	elseif tipo == "trocar" and type(arg) == "number" and d.pets[arg] then
		d.ativo = arg
		vestir(plr)
	end
	enviar(plr)
	return true
end

function salvar(plr: Player)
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
	local d: Dados = { moedas = 50, pets = {}, ativo = 1 }
	if okStore then
		local okCarga = pcall(function()
			local v = Store:GetAsync("u" .. plr.UserId)
			if type(v) == "table" and type(v.pets) == "table" then
				d.moedas, d.ativo = tonumber(v.moedas) or 50, tonumber(v.ativo) or 1
				for _, p in v.pets do
					if type(p) == "table" and porId[p.id] then
						table.insert(d.pets, {
							id = p.id,
							xp = tonumber(p.xp) or 0,
							fome = tonumber(p.fome) or 80,
							alegria = tonumber(p.alegria) or 80,
						})
					end
				end
			end
		end)
		if not okCarga then
			plr:SetAttribute("SemSave_" .. script.Name, true) -- não salvar por cima do que não carregou
		end
	end
	dados[plr] = d
	plr.CharacterAdded:Connect(function()
		task.wait(0.5)
		vestir(plr)
	end)
	enviar(plr)
end)
Players.PlayerRemoving:Connect(function(plr)
	salvar(plr)
	if modelos[plr] then
		modelos[plr]:Destroy()
	end
	dados[plr], modelos[plr] = nil, nil
end)
game:BindToClose(function()
	for _, p in Players:GetPlayers() do
		salvar(p)
	end
end)

local t = 0
while true do
	task.wait(2)
	t += 2
	for plr, d in dados do
		local p = d.pets[d.ativo]
		if p then
			p.fome = math.max(0, p.fome - 1)
			p.alegria = math.max(0, p.alegria - 0.8)
			local cuidado = (p.fome + p.alegria) / 200 -- bem cuidado cresce e rende mais
			p.xp += 1 + 3 * cuidado
			d.moedas += math.floor((1 + nivel(p)) * (0.5 + cuidado) * mult(plr))
			if t % 20 == 0 then
				vestir(plr)
			end
		end
		enviar(plr)
		if t % 60 == 0 then
			task.spawn(salvar, plr)
		end
	end
end

--!strict
-- Legend Nights / Noites das Lendas: de dia junte lenha; de noite a lenda da vez ataca quem sai da luz da fogueira.
-- Cada noite é uma lenda com regra própria. Susto por tensão, sem sangue. Cooperativo.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")
local DSS = game:GetService("DataStoreService")

local Estado = Instance.new("RemoteEvent")
Estado.Name = "Estado"
Estado.Parent = RS
local Pegar = Instance.new("RemoteEvent")
Pegar.Name = "Pegar"
Pegar.Parent = RS

local okStore, Store = pcall(function()
	return DSS:GetDataStore("lendas_v1")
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

-- cada lenda muda a regra da noite
local LENDAS = {
	{
		en = "Curupira",
		pt = "Curupira",
		cor = Color3.fromRGB(230, 90, 30),
		vel = 15,
		qtd = 1,
		raio = 1.0,
		dica = { en = "Fast. Stay close to the fire.", pt = "Rápido. Fique perto do fogo." },
	},
	{
		en = "Headless Mule",
		pt = "Mula sem Cabeça",
		cor = Color3.fromRGB(255, 140, 0),
		vel = 20,
		qtd = 1,
		raio = 0.8,
		dica = { en = "Its flames shrink the light.", pt = "As chamas dela encolhem a luz." },
	},
	{
		en = "Saci",
		pt = "Saci",
		cor = Color3.fromRGB(200, 30, 30),
		vel = 12,
		qtd = 3,
		raio = 1.0,
		dica = { en = "Three of them. They steal firewood.", pt = "São três. Eles roubam lenha." },
	},
	{
		en = "Cuca",
		pt = "Cuca",
		cor = Color3.fromRGB(60, 150, 70),
		vel = 10,
		qtd = 2,
		raio = 0.6,
		dica = { en = "Slow, but the night is darker.", pt = "Lenta, mas a noite é mais escura." },
	},
	{
		en = "Boitata",
		pt = "Boitatá",
		cor = Color3.fromRGB(60, 200, 255),
		vel = 17,
		qtd = 2,
		raio = 0.9,
		dica = { en = "Fire snake. Never stand still.", pt = "Cobra de fogo. Não fique parado." },
	},
}
local DIA, NOITE = 70, 80 -- segundos
local noite, fase, resta, lenha = 0, "dia", DIA, 6
local recorde: { [Player]: number } = {}
local carga: { [Player]: number } = {}
local rng = Random.new()

Lighting.Brightness = 2
local atm = Instance.new("Atmosphere")
atm.Density = 0.35
atm.Parent = Lighting
local chao = Instance.new("Part")
chao.Anchored = true
chao.Size = Vector3.new(500, 4, 500)
chao.Position = Vector3.new(0, -2, 0)
chao.Material = Enum.Material.Grass
chao.Color = Color3.fromRGB(52, 84, 58)
chao.Parent = workspace
local sp = Instance.new("SpawnLocation")
sp.Anchored, sp.CanCollide = true, false
sp.Transparency = 1
sp.Size = Vector3.new(8, 1, 8)
sp.Position = Vector3.new(6, 0.5, 6)
sp.Parent = workspace

local fogueira = Instance.new("Part")
fogueira.Name = "Fogueira"
fogueira.Anchored = true
fogueira.Shape = Enum.PartType.Cylinder
fogueira.Size = Vector3.new(1.2, 7, 7)
fogueira.CFrame = CFrame.new(0, 0.6, 0) * CFrame.Angles(0, 0, math.rad(90))
fogueira.Material = Enum.Material.Slate
fogueira.Color = Color3.fromRGB(80, 70, 66)
fogueira.Parent = workspace
local fogo = Instance.new("Fire")
fogo.Size = 12
fogo.Heat = 14
fogo.Parent = fogueira
local luz = Instance.new("PointLight")
luz.Color = Color3.fromRGB(255, 170, 90)
luz.Brightness = 3
luz.Range = 50
luz.Parent = fogueira

local arvores = Instance.new("Folder")
arvores.Name = "Lenha"
arvores.Parent = workspace
local function novaLenha()
	local ang, d = rng:NextNumber(0, math.pi * 2), rng:NextNumber(70, 220)
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide = true, false
	p.Size = Vector3.new(1.4, 1.4, 4)
	p.Material = Enum.Material.Wood
	p.Color = Color3.fromRGB(120, 84, 56)
	p.Position = Vector3.new(math.cos(ang) * d, 0.8, math.sin(ang) * d)
	p.Parent = arvores
end
for _ = 1, 40 do
	novaLenha()
end
for _ = 1, 70 do -- mata fechada: troncos altos
	local ang, d = rng:NextNumber(0, math.pi * 2), rng:NextNumber(60, 240)
	local t = Instance.new("Part")
	t.Anchored = true
	t.Size = Vector3.new(3, 34, 3)
	t.Position = Vector3.new(math.cos(ang) * d, 17, math.sin(ang) * d)
	t.Material = Enum.Material.Wood
	t.Color = Color3.fromRGB(58, 44, 36)
	t.Parent = workspace
end

local function raioLuz(): number
	local l = if fase == "noite" then LENDAS[(noite - 1) % #LENDAS + 1] else nil
	return math.clamp(14 + lenha * 3.2, 14, 62) * (if l then l.raio else 1)
end

local function enviar()
	local l = LENDAS[noite % #LENDAS + (if fase == "noite" then 0 else 1)]
	if fase == "noite" then
		l = LENDAS[(noite - 1) % #LENDAS + 1]
	end
	for _, p in Players:GetPlayers() do
		Estado:FireClient(p, {
			fase = fase,
			resta = resta,
			noite = noite,
			lenha = lenha,
			raio = raioLuz(),
			lenda = l,
			carga = carga[p] or 0,
			recorde = recorde[p] or 0,
		})
	end
end

-- pegar lenha (até 3 por viagem) e entregar na fogueira
Pegar.OnServerEvent:Connect(function(plr)
	local raiz = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not raiz then
		return
	end
	if (raiz.Position - fogueira.Position).Magnitude < 14 and (carga[plr] or 0) > 0 then
		lenha = math.min(lenha + (carga[plr] or 0), 15)
		carga[plr] = 0
	elseif (carga[plr] or 0) < 3 then
		for _, a in arvores:GetChildren() do
			if a:IsA("BasePart") and (a.Position - raiz.Position).Magnitude < 9 then
				a:Destroy()
				carga[plr] = (carga[plr] or 0) + 1
				task.delay(25, novaLenha)
				break
			end
		end
	end
	enviar()
end)

local monstros = Instance.new("Folder")
monstros.Name = "Lendas"
monstros.Parent = workspace
local function soltar(l)
	monstros:ClearAllChildren()
	for i = 1, l.qtd + noite // 5 do -- a cada 5 noites vem mais um
		local m = Instance.new("Part")
		m.Shape = Enum.PartType.Ball
		m.Size = Vector3.one * 6
		m.Anchored, m.CanCollide = true, false
		m.Material = Enum.Material.Neon
		m.Color = l.cor
		local ang = rng:NextNumber(0, math.pi * 2)
		m.Position = Vector3.new(math.cos(ang) * 200, 3.5, math.sin(ang) * 200)
		local pl = Instance.new("PointLight")
		pl.Color = l.cor
		pl.Range = 16
		pl.Parent = m
		m.Parent = monstros
	end
end

Players.PlayerAdded:Connect(function(plr)
	carga[plr] = 0
	if okStore then
		local okCarga = pcall(function()
			recorde[plr] = tonumber(Store:GetAsync("u" .. plr.UserId)) or 0
		end)
		if not okCarga then
			plr:SetAttribute("SemSave_" .. script.Name, true) -- não salvar por cima do que não carregou
		end
	end
	local ls = Instance.new("Folder")
	ls.Name = "leaderstats"
	local n = Instance.new("IntValue")
	n.Name = "Nights"
	n.Value = recorde[plr] or 0
	n.Parent = ls
	ls.Parent = plr
end)
Players.PlayerRemoving:Connect(function(plr)
	if okStore and recorde[plr] then
		if not plr:GetAttribute("SemSave_" .. script.Name) then
			pcall(function()
				gravar(Store, "u" .. plr.UserId, recorde[plr])
			end)
		end
	end
	carga[plr], recorde[plr] = nil, nil
end)

while true do
	task.wait(0.5)
	resta -= 0.5
	if resta <= 0 then
		if fase == "dia" then
			fase, resta, noite = "noite", NOITE, noite + 1
			soltar(LENDAS[(noite - 1) % #LENDAS + 1])
		else
			fase, resta = "dia", DIA
			monstros:ClearAllChildren()
			for _, p in Players:GetPlayers() do -- quem está vivo ao amanhecer conta a noite
				local h = p.Character and p.Character:FindFirstChildOfClass("Humanoid")
				if h and h.Health > 0 then
					recorde[p] = math.max(recorde[p] or 0, noite)
					local v = p:FindFirstChild("leaderstats") and (p :: any).leaderstats:FindFirstChild("Nights")
					if v then
						v.Value = recorde[p]
					end
				end
			end
		end
	end
	Lighting.ClockTime = if fase == "dia" then 12 else 0
	Lighting.Ambient = if fase == "dia" then Color3.fromRGB(120, 120, 120) else Color3.fromRGB(8, 8, 14)
	if fase == "noite" then
		lenha = math.max(0, lenha - 0.045) -- o fogo consome lenha
		local l = LENDAS[(noite - 1) % #LENDAS + 1]
		local r = raioLuz()
		for _, m in monstros:GetChildren() do
			local mp = m :: BasePart
			local alvo: BasePart?, dist = nil, 9e9
			for _, p in Players:GetPlayers() do
				local raiz = p.Character and p.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
				local h = p.Character and p.Character:FindFirstChildOfClass("Humanoid")
				if raiz and h and h.Health > 0 and (raiz.Position - fogueira.Position).Magnitude > r then -- só quem está fora da luz
					local d = (raiz.Position - mp.Position).Magnitude
					if d < dist then
						alvo, dist = raiz, d
					end
				end
			end
			local destino = if alvo
				then alvo.Position
				else fogueira.Position + (mp.Position - fogueira.Position).Unit * (r + 12)
			local dir = (destino - mp.Position) * Vector3.new(1, 0, 1)
			if dir.Magnitude > 2 then
				mp.Position += dir.Unit * l.vel * 0.5
			end
			if alvo and dist < 7 then
				local h = (alvo.Parent :: Model):FindFirstChildOfClass("Humanoid")
				if h then
					h:TakeDamage(35)
				end
			end
		end
	end
	luz.Range = raioLuz()
	fogo.Size = math.clamp(3 + lenha, 3, 18)
	if resta % 1 == 0 then
		enviar()
	end
end

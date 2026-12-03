--!strict
-- Wild Survival: fome, sede, crescer comendo e bebendo, fugir do predador, dia e noite. Sem sangue.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local DSS = game:GetService("DataStoreService")
local Lighting = game:GetService("Lighting")

local Estado = Instance.new("RemoteEvent")
Estado.Name = "Estado"
Estado.Parent = RS
local Usar = Instance.new("RemoteEvent")
Usar.Name = "Usar"
Usar.Parent = RS

local okStore, Store = pcall(function()
	return DSS:GetDataStore("sobrevivencia_v1")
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

type Dados = { fome: number, sede: number, xp: number, nivel: number, recorde: number, vivoDesde: number }
local dados: { [Player]: Dados } = {}
local MAPA = 400

-- mundo
local chao = Instance.new("Part")
chao.Anchored = true
chao.Size = Vector3.new(MAPA * 2, 4, MAPA * 2)
chao.Position = Vector3.new(0, -2, 0)
chao.Material = Enum.Material.Grass
chao.Color = Color3.fromRGB(88, 140, 78)
chao.Parent = workspace
local lago = Instance.new("Part")
lago.Name = "Lago"
lago.Anchored = true
lago.Shape = Enum.PartType.Cylinder
lago.Size = Vector3.new(0.6, 110, 110)
lago.CFrame = CFrame.new(120, 0.2, -80) * CFrame.Angles(0, 0, math.rad(90))
lago.Material = Enum.Material.Glass
lago.Color = Color3.fromRGB(70, 150, 220)
lago.CanCollide = false
lago.Parent = workspace
local sp = Instance.new("SpawnLocation")
sp.Anchored = true
sp.Transparency = 1
sp.CanCollide = false
sp.Size = Vector3.new(10, 1, 10)
sp.Position = Vector3.new(0, 0.5, 0)
sp.Parent = workspace

local comidas = Instance.new("Folder")
comidas.Name = "Comidas"
comidas.Parent = workspace
local rng = Random.new()
local function novaComida()
	local p = Instance.new("Part")
	p.Shape = Enum.PartType.Ball
	p.Size = Vector3.one * 2.2
	p.Anchored = true
	p.CanCollide = false
	p.Material = Enum.Material.SmoothPlastic
	p.Color = Color3.fromRGB(220, 60, 90)
	p.Position = Vector3.new(rng:NextNumber(-MAPA + 30, MAPA - 30), 1.4, rng:NextNumber(-MAPA + 30, MAPA - 30))
	p.Parent = comidas
end
for _ = 1, 90 do
	novaComida()
end
for _ = 1, 60 do -- árvores simples para o mapa não ficar vazio
	local pos = Vector3.new(rng:NextNumber(-MAPA, MAPA), 0, rng:NextNumber(-MAPA, MAPA))
	local tronco = Instance.new("Part")
	tronco.Anchored = true
	tronco.Size = Vector3.new(3, 16, 3)
	tronco.Position = pos + Vector3.new(0, 8, 0)
	tronco.Material = Enum.Material.Wood
	tronco.Color = Color3.fromRGB(110, 80, 54)
	tronco.Parent = workspace
	local copa = Instance.new("Part")
	copa.Anchored = true
	copa.Shape = Enum.PartType.Ball
	copa.Size = Vector3.one * 18
	copa.Position = pos + Vector3.new(0, 20, 0)
	copa.Material = Enum.Material.Grass
	copa.Color = Color3.fromRGB(60, 120, 60)
	copa.CanCollide = false
	copa.Parent = workspace
end

local function xpDoNivel(n: number): number
	return 40 * n * n
end

local function enviar(plr: Player)
	local d = dados[plr]
	if d then
		Estado:FireClient(plr, {
			fome = d.fome,
			sede = d.sede,
			xp = d.xp,
			nivel = d.nivel,
			prox = xpDoNivel(d.nivel),
			recorde = d.recorde,
			vivo = os.time() - d.vivoDesde,
		})
	end
end

local function aplicarTamanho(plr: Player)
	local d, ch = dados[plr], plr.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	if d and ch and hum then
		ch:ScaleTo(math.min(0.7 + d.nivel * 0.06, 2.2)) -- cresce com o nível
		hum.WalkSpeed = 18 + math.min(d.nivel, 15)
		hum.MaxHealth = 100 + d.nivel * 15
		hum.Health = hum.MaxHealth
	end
end

local function ganhar(plr: Player, xp: number)
	local d = dados[plr]
	d.xp += xp
	while d.xp >= xpDoNivel(d.nivel) do
		d.xp -= xpDoNivel(d.nivel)
		d.nivel += 1
		aplicarTamanho(plr)
		local ls = plr:FindFirstChild("leaderstats")
		local v = ls and ls:FindFirstChild("Level")
		if v then
			(v :: IntValue).Value = d.nivel
		end
	end
end

-- comer e beber: o servidor confere a distância
Usar.OnServerEvent:Connect(function(plr)
	local d, ch = dados[plr], plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not d or not raiz then
		return
	end
	if (raiz.Position - lago.Position).Magnitude < 62 then
		d.sede = math.min(100, d.sede + 35)
		ganhar(plr, 3)
	end
	for _, c in comidas:GetChildren() do
		if c:IsA("BasePart") and (c.Position - raiz.Position).Magnitude < 9 then
			c:Destroy()
			d.fome = math.min(100, d.fome + 30)
			ganhar(plr, 12)
			task.delay(20, novaComida)
			break
		end
	end
	enviar(plr)
end)

-- predador: persegue o jogador mais próximo e menor que ele; tira vida ao encostar
local predadores = Instance.new("Folder")
predadores.Name = "Predadores"
predadores.Parent = workspace
for i = 1, 5 do
	local p = Instance.new("Part")
	p.Name = "Predador"
	p.Shape = Enum.PartType.Ball
	p.Size = Vector3.one * 7
	p.Anchored = true
	p.CanCollide = false
	p.Material = Enum.Material.SmoothPlastic
	p.Color = Color3.fromRGB(60, 50, 60)
	p.Position = Vector3.new(rng:NextNumber(-300, 300), 3.5, rng:NextNumber(-300, 300))
	p:SetAttribute("Nivel", 4 + i * 3)
	p.Parent = predadores
end

local function salvar(plr: Player)
	local d = dados[plr]
	if d and okStore then
		if not plr:GetAttribute("SemSave_" .. script.Name) then
			pcall(function()
				gravar(Store, "u" .. plr.UserId, { xp = d.xp, nivel = d.nivel, recorde = d.recorde })
			end)
		end
	end
end

Players.PlayerAdded:Connect(function(plr)
	local v
	if okStore then
		local okCarga = pcall(function()
			v = Store:GetAsync("u" .. plr.UserId)
		end)
		if not okCarga then
			plr:SetAttribute("SemSave_" .. script.Name, true) -- não salvar por cima do que não carregou
		end
	end
	local d: Dados = { fome = 100, sede = 100, xp = 0, nivel = 1, recorde = 0, vivoDesde = os.time() }
	if type(v) == "table" then
		d.xp, d.nivel, d.recorde = tonumber(v.xp) or 0, math.max(1, tonumber(v.nivel) or 1), tonumber(v.recorde) or 0
	end
	dados[plr] = d
	local ls = Instance.new("Folder")
	ls.Name = "leaderstats"
	local n = Instance.new("IntValue")
	n.Name = "Level"
	n.Value = d.nivel
	n.Parent = ls
	ls.Parent = plr
	plr.CharacterAdded:Connect(function(ch)
		d.fome, d.sede, d.vivoDesde = 100, 100, os.time()
		task.wait(0.5)
		aplicarTamanho(plr)
		local hum = ch:FindFirstChildOfClass("Humanoid")
		if hum then
			hum.Died:Connect(function()
				d.recorde = math.max(d.recorde, os.time() - d.vivoDesde)
				d.nivel = math.max(1, d.nivel - 1) -- morrer custa um nível
				d.xp = 0
			end)
		end
	end)
end)
Players.PlayerRemoving:Connect(function(plr)
	salvar(plr)
	dados[plr] = nil
end)
game:BindToClose(function()
	for _, p in Players:GetPlayers() do
		salvar(p)
	end
end)

local t = 0
while true do
	task.wait(0.5)
	t += 0.5
	Lighting.ClockTime = (8 + t / 30) % 24 -- um dia a cada 12 minutos
	for plr, d in dados do
		local ch = plr.Character
		local hum = ch and ch:FindFirstChildOfClass("Humanoid")
		local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
		if hum and raiz and hum.Health > 0 then
			d.fome = math.max(0, d.fome - 0.35)
			d.sede = math.max(0, d.sede - 0.5)
			if d.fome == 0 or d.sede == 0 then
				hum:TakeDamage(4)
			elseif d.fome > 60 and d.sede > 60 then
				hum.Health = math.min(hum.MaxHealth, hum.Health + 2)
			end
			if t % 2 == 0 then
				ganhar(plr, 1) -- sobreviver também dá experiência
				enviar(plr)
			end
		end
	end
	for _, p in predadores:GetChildren() do
		local pr = p :: BasePart
		local alvo: BasePart?, dist = nil, 140
		for plr, d in dados do
			local raiz = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
			if raiz and d.nivel < (pr:GetAttribute("Nivel") :: number) then
				local dd = (raiz.Position - pr.Position).Magnitude
				if dd < dist then
					alvo, dist = raiz, dd
				end
			end
		end
		if alvo then
			local dir = (alvo.Position - pr.Position) * Vector3.new(1, 0, 1)
			if dir.Magnitude > 1 then
				pr.Position += dir.Unit * 8.5 -- um pouco mais lento que o jogador
			end
			if dist < 7 then
				local hum = (alvo.Parent :: Model):FindFirstChildOfClass("Humanoid")
				if hum then
					hum:TakeDamage(18)
				end
			end
		end
	end
	if t % 60 == 0 then
		for _, p in Players:GetPlayers() do
			task.spawn(salvar, p)
		end
	end
end

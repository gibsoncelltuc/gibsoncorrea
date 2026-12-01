--!strict
-- Ragdoll Arena: soco derruba o alvo como boneco de pano. Sem sangue. Força cresce com o uso; moedas compram poder.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local DSS = game:GetService("DataStoreService")
local Debris = game:GetService("Debris")

local Soco = Instance.new("RemoteEvent")
Soco.Name = "Soco"
Soco.Parent = RS
local Comprar = Instance.new("RemoteFunction")
Comprar.Name = "Comprar"
Comprar.Parent = RS
local Estado = Instance.new("RemoteEvent")
Estado.Name = "Estado"
Estado.Parent = RS

local okStore, Store = pcall(function()
	return DSS:GetDataStore("ragdoll_v1")
end)

type Dados = { moedas: number, poder: number, nocautes: number }
local dados: { [Player]: Dados } = {}
local ultimo: { [Player]: number } = {}
local ALCANCE, ESPERA, CAIDO = 9, 0.45, 2.5

-- arena
local chao = Instance.new("Part")
chao.Anchored = true
chao.Size = Vector3.new(220, 4, 220)
chao.Position = Vector3.new(0, -2, 0)
chao.Material = Enum.Material.SmoothPlastic
chao.Color = Color3.fromRGB(70, 120, 200)
chao.Parent = workspace
for i = 0, 3 do
	local m = Instance.new("Part")
	m.Anchored = true
	m.Size = Vector3.new(220, 30, 4)
	m.CFrame = CFrame.Angles(0, math.rad(i * 90), 0) * CFrame.new(0, 13, 110)
	m.Material = Enum.Material.ForceField
	m.Color = Color3.fromRGB(255, 255, 255)
	m.Transparency = 0.6
	m.Parent = workspace
end
local sp = Instance.new("SpawnLocation")
sp.Anchored = true
sp.Size = Vector3.new(16, 1, 16)
sp.Position = Vector3.new(0, 0.5, 0)
sp.Color = Color3.fromRGB(255, 221, 87)
sp.Parent = workspace

local function custoPoder(d: Dados): number
	return math.floor(50 * 1.6 ^ (d.poder - 1))
end

local function enviar(plr: Player)
	local d = dados[plr]
	if d then
		Estado:FireClient(plr, { moedas = d.moedas, poder = d.poder, nocautes = d.nocautes, custo = custoPoder(d) })
	end
end

-- transforma as juntas em bolas soltas por um tempo e devolve depois
local function derrubar(modelo: Model, impulso: Vector3)
	local hum = modelo:FindFirstChildOfClass("Humanoid")
	local raiz = modelo:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not hum or not raiz or modelo:GetAttribute("Caido") then
		return false
	end
	modelo:SetAttribute("Caido", true)
	hum.PlatformStand = true
	local desfeitos = {}
	for _, j in modelo:GetDescendants() do
		if j:IsA("Motor6D") and j.Part0 and j.Part1 and j.Name ~= "RootJoint" and j.Name ~= "Root" then
			local a0 = Instance.new("Attachment")
			a0.CFrame = j.C0
			a0.Parent = j.Part0
			local a1 = Instance.new("Attachment")
			a1.CFrame = j.C1
			a1.Parent = j.Part1
			local b = Instance.new("BallSocketConstraint")
			b.Attachment0, b.Attachment1 = a0, a1
			b.LimitsEnabled = true
			b.UpperAngle = 50
			b.Parent = j.Part0
			j.Enabled = false
			table.insert(desfeitos, { j, a0, a1, b })
		end
	end
	raiz.AssemblyLinearVelocity = impulso
	raiz.AssemblyAngularVelocity = Vector3.new(math.random(-8, 8), math.random(-8, 8), math.random(-8, 8))
	task.delay(CAIDO, function()
		for _, t in desfeitos do
			t[1].Enabled = true
			t[2]:Destroy()
			t[3]:Destroy()
			t[4]:Destroy()
		end
		if hum.Parent then
			hum.PlatformStand = false
			hum:ChangeState(Enum.HumanoidStateType.GettingUp)
		end
		modelo:SetAttribute("Caido", nil)
	end)
	return true
end

-- bonecos de treino para quem está sozinho
local bonecos = Instance.new("Folder")
bonecos.Name = "Bonecos"
bonecos.Parent = workspace
local function criarBoneco(i: number)
	local ok, rig = pcall(function()
		return Players:CreateHumanoidModelFromDescription(Instance.new("HumanoidDescription"), Enum.HumanoidRigType.R15)
	end)
	if ok and rig then
		rig.Name = "Boneco" .. i
		local ang = i / 8 * math.pi * 2
		rig:PivotTo(CFrame.new(math.cos(ang) * 45, 4, math.sin(ang) * 45))
		rig.Parent = bonecos
	end
end
task.spawn(function()
	for i = 1, 8 do
		criarBoneco(i)
	end
end)

local function alvoPerto(plr: Player, origem: Vector3): Model?
	local melhor: Model?, dist = nil, ALCANCE
	local function testar(m: Instance)
		local r = m:FindFirstChild("HumanoidRootPart")
		if m:IsA("Model") and r and r:IsA("BasePart") and m ~= plr.Character and not m:GetAttribute("Caido") then
			local d = (r.Position - origem).Magnitude
			if d < dist then
				melhor, dist = m, d
			end
		end
	end
	for _, p in Players:GetPlayers() do
		if p.Character then
			testar(p.Character)
		end
	end
	for _, b in bonecos:GetChildren() do
		testar(b)
	end
	return melhor
end

Soco.OnServerEvent:Connect(function(plr)
	local d, ch = dados[plr], plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	local agora = os.clock()
	if not d or not raiz or (ch :: Model):GetAttribute("Caido") or agora - (ultimo[plr] or 0) < ESPERA then
		return
	end
	ultimo[plr] = agora
	local alvo = alvoPerto(plr, raiz.Position)
	if not alvo then
		return
	end
	local ar = alvo:FindFirstChild("HumanoidRootPart") :: BasePart
	local dir = (ar.Position - raiz.Position).Unit
	local forca = 45 + d.poder * 6
	if derrubar(alvo, dir * forca + Vector3.new(0, forca * 0.6, 0)) then
		d.nocautes += 1
		d.moedas += 5 + d.poder * 2
		local ls = plr:FindFirstChild("leaderstats")
		local v = ls and ls:FindFirstChild("KOs")
		if v then
			(v :: IntValue).Value = d.nocautes
		end
		local e = Instance.new("Part") -- estrelinha de impacto, sem sangue
		e.Shape = Enum.PartType.Ball
		e.Size = Vector3.one * 2.5
		e.Material = Enum.Material.Neon
		e.Color = Color3.fromRGB(255, 221, 87)
		e.Anchored, e.CanCollide = true, false
		e.Position = ar.Position
		e.Parent = workspace
		Debris:AddItem(e, 0.15)
		enviar(plr)
	end
end)

-- Poder especial (a partir do poder 3): pisão que derruba todos em volta; espera de 12 segundos
local Especial = Instance.new("RemoteEvent")
Especial.Name = "Especial"
Especial.Parent = RS
local ultimoEspecial: { [Player]: number } = {}
Especial.OnServerEvent:Connect(function(plr)
	local d, ch = dados[plr], plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not d or not raiz or d.poder < 3 or os.clock() - (ultimoEspecial[plr] or 0) < 12 then
		return
	end
	ultimoEspecial[plr] = os.clock()
	local onda = Instance.new("Part")
	onda.Shape = Enum.PartType.Cylinder
	onda.Size = Vector3.new(0.4, 44, 44)
	onda.CFrame = CFrame.new(raiz.Position - Vector3.new(0, 2.6, 0)) * CFrame.Angles(0, 0, math.rad(90))
	onda.Material = Enum.Material.Neon
	onda.Color = Color3.fromRGB(129, 212, 250)
	onda.Transparency = 0.4
	onda.Anchored, onda.CanCollide = true, false
	onda.Parent = workspace
	Debris:AddItem(onda, 0.3)
	local alvos = {}
	for _, p in Players:GetPlayers() do
		if p ~= plr and p.Character then
			table.insert(alvos, p.Character)
		end
	end
	for _, b in bonecos:GetChildren() do
		table.insert(alvos, b)
	end
	local n = 0
	for _, m in alvos do
		local r = m:FindFirstChild("HumanoidRootPart")
		if r and r:IsA("BasePart") and (r.Position - raiz.Position).Magnitude < 22 then
			local dir = (r.Position - raiz.Position).Unit
			if derrubar(m :: Model, dir * 60 + Vector3.new(0, 55, 0)) then
				n += 1
			end
		end
	end
	d.nocautes += n
	d.moedas += n * (5 + d.poder * 2)
	enviar(plr)
end)

Comprar.OnServerInvoke = function(plr: Player): any
	local d = dados[plr]
	if d and d.moedas >= custoPoder(d) then
		d.moedas -= custoPoder(d)
		d.poder += 1
		enviar(plr)
		return true
	end
	return false
end

local function salvar(plr: Player)
	local d = dados[plr]
	if d and okStore then
		pcall(function()
			Store:SetAsync("u" .. plr.UserId, d)
		end)
	end
end

Players.PlayerAdded:Connect(function(plr)
	local v
	if okStore then
		pcall(function()
			v = Store:GetAsync("u" .. plr.UserId)
		end)
	end
	local d: Dados = { moedas = 0, poder = 1, nocautes = 0 }
	if type(v) == "table" then
		d.moedas, d.poder, d.nocautes =
			tonumber(v.moedas) or 0, math.max(1, tonumber(v.poder) or 1), tonumber(v.nocautes) or 0
	end
	dados[plr] = d
	local ls = Instance.new("Folder")
	ls.Name = "leaderstats"
	local k = Instance.new("IntValue")
	k.Name = "KOs"
	k.Value = d.nocautes
	k.Parent = ls
	ls.Parent = plr
	enviar(plr)
end)
Players.PlayerRemoving:Connect(function(plr)
	salvar(plr)
	dados[plr], ultimo[plr] = nil, nil
end)
game:BindToClose(function()
	for _, p in Players:GetPlayers() do
		salvar(p)
	end
end)
while true do
	task.wait(60)
	for _, p in Players:GetPlayers() do
		task.spawn(salvar, p)
	end
end

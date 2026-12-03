--!strict
-- Ragdoll Arena: soco derruba o alvo como boneco de pano. Sem sangue. Força cresce com o uso; moedas compram poder.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local DSS = game:GetService("DataStoreService")
local Debris = game:GetService("Debris")
local VFX = require(script.Parent:WaitForChild("VFX"))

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

type Dados = { moedas: number, poder: number, nocautes: number, katana: boolean? }
local dados: { [Player]: Dados } = {}
local empunhar: (Model) -> () -- definida na parte da katana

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
		d.moedas += math.floor((5 + d.poder * 2) * mult(plr))
		local ls = plr:FindFirstChild("leaderstats")
		local v = ls and ls:FindFirstChild("KOs")
		if v then
			(v :: IntValue).Value = d.nocautes
		end
		VFX.golpe(ar.Position, Color3.fromRGB(255, 210, 80), d.poder / 15)
		local braco = (ch :: Model):FindFirstChild("RightHand") or (ch :: Model):FindFirstChild("Right Arm")
		if braco and braco:IsA("BasePart") then
			VFX.rastro(braco, Color3.fromRGB(255, 210, 80))
		end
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
	VFX.golpe(raiz.Position - Vector3.new(0, 2.5, 0), Color3.fromRGB(129, 212, 250), 1)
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
	d.moedas += math.floor(n * (5 + d.poder * 2) * mult(plr))
	enviar(plr)
end)

-- ONDA DE ENERGIA (a partir do poder 5): atravessa a arena derrubando quem estiver no caminho. Espera de 8 s.
-- O tipo da onda muda com o poder: energia, gelo, fogo, raio, sombra, aura.
local OndaEv = Instance.new("RemoteEvent")
OndaEv.Name = "Onda"
OndaEv.Parent = RS
local ultimaOnda: { [Player]: number } = {}
local ORDEM = { "energia", "gelo", "fogo", "raio", "sombra", "aura" }
OndaEv.OnServerEvent:Connect(function(plr)
	local d, ch = dados[plr], plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not d or not raiz or d.poder < 5 or os.clock() - (ultimaOnda[plr] or 0) < 8 then
		return
	end
	ultimaOnda[plr] = os.clock()
	local tipo = ORDEM[math.min((d.poder - 5) // 3 + 1, #ORDEM)]
	local alvos = {}
	for _, p in Players:GetPlayers() do
		if p ~= plr and p.Character then
			table.insert(alvos, p.Character)
		end
	end
	for _, b in bonecos:GetChildren() do
		table.insert(alvos, b :: Model)
	end
	VFX.onda(raiz.CFrame * CFrame.new(0, 0.5, -3), tipo, 90, function(m)
		local r = m:FindFirstChild("HumanoidRootPart") :: BasePart?
		if r and derrubar(m, raiz.CFrame.LookVector * 80 + Vector3.new(0, 50, 0)) then
			d.nocautes += 1
			d.moedas += math.floor((5 + d.poder * 2) * mult(plr))
			enviar(plr)
		end
	end, alvos)
end)

-- KATANA LENDÁRIA (como o reel "da foto para espada"): fica cravada num pedestal na arena.
-- A partir do poder 4, o jogador puxa a espada (fica salva) e ganha o CORTE (tecla E): meia-lua que derruba
-- quem estiver na frente. Modelo e pedestal vêm do Blender (ReplicatedStorage/VFXMeshes: Katana, Pedestal);
-- sem eles, são montados com peças. O brilho, a aura e o corte são efeitos do Roblox, nunca do modelo.
local PODER_KATANA = 4
local AZUL = Color3.fromRGB(90, 170, 255)
local function malha(nome: string): BasePart?
	local pasta = RS:FindFirstChild("VFXMeshes")
	local m = pasta and pasta:FindFirstChild(nome)
	return if m and m:IsA("BasePart") then m:Clone() else nil
end
local function bloco(
	pai: Instance,
	forma: Enum.PartType,
	tam: Vector3,
	cf: CFrame,
	cor: Color3,
	mat: Enum.Material?
): Part
	local p = Instance.new("Part")
	p.Shape, p.Size, p.CFrame, p.Color = forma, tam, cf, cor
	p.Material = mat or Enum.Material.SmoothPlastic
	p.Anchored = true
	p.Parent = pai
	return p
end
-- espada montada com peças, com a ponta em -Y (cabo em cima) a partir de "base" (a guarda)
local function espadaDePecas(pai: Instance, base: CFrame, escala: number): BasePart
	local e = escala
	local guarda = bloco(
		pai,
		Enum.PartType.Cylinder,
		Vector3.new(0.12, 0.9, 0.9) * e,
		base * CFrame.Angles(0, 0, math.rad(90)),
		Color3.fromRGB(220, 170, 60),
		Enum.Material.Metal
	)
	bloco(
		pai,
		Enum.PartType.Block,
		Vector3.new(0.45, 5.2, 0.1) * e,
		base * CFrame.new(0, -2.66 * e, 0),
		Color3.fromRGB(215, 225, 240),
		Enum.Material.Metal
	)
	bloco(
		pai,
		Enum.PartType.Block,
		Vector3.new(0.28, 1.9, 0.28) * e,
		base * CFrame.new(0, 1.0 * e, 0),
		Color3.fromRGB(25, 35, 90),
		Enum.Material.Fabric
	)
	return guarda
end

local pedestal = Instance.new("Model")
pedestal.Name = "PedestalKatana"
local PED = CFrame.new(0, 0, -78)
local pm = malha("Pedestal")
if pm then
	pm.Anchored = true
	pm.Size *= 5 / pm.Size.Y
	pm.CFrame = PED * CFrame.new(0, pm.Size.Y / 2, 0)
	pm.Parent = pedestal
else
	for i, r in { 13, 10.5, 8 } do
		bloco(
			pedestal,
			Enum.PartType.Cylinder,
			Vector3.new(1.6, r * 2, r * 2),
			PED * CFrame.new(0, 0.8 + (i - 1) * 1.6, 0) * CFrame.Angles(0, 0, math.rad(90)),
			Color3.fromRGB(225, 230, 240),
			Enum.Material.Marble
		)
	end
	for k = 0, 3 do
		local a = math.rad(45 + k * 90)
		local pos = PED * CFrame.new(math.cos(a) * 6, 0, math.sin(a) * 6)
		bloco(
			pedestal,
			Enum.PartType.Cylinder,
			Vector3.new(11, 1.2, 1.2),
			pos * CFrame.new(0, 10.3, 0) * CFrame.Angles(0, 0, math.rad(90)),
			Color3.fromRGB(40, 100, 230),
			Enum.Material.SmoothPlastic
		)
		bloco(
			pedestal,
			Enum.PartType.Ball,
			Vector3.one * 1.6,
			pos * CFrame.new(0, 16.3, 0),
			Color3.fromRGB(230, 180, 60),
			Enum.Material.Metal
		)
	end
	bloco(
		pedestal,
		Enum.PartType.Block,
		Vector3.new(4, 2.4, 4),
		PED * CFrame.new(0, 6, 0),
		Color3.fromRGB(225, 230, 240),
		Enum.Material.Marble
	)
end
-- espada cravada: ponta para baixo, entrando no bloco do meio
local exibida: BasePart
local km = malha("Katana")
if km then
	km.Anchored = true
	km.Size *= 9 / km.Size.Y
	km.CFrame = PED * CFrame.new(0, 7.2 + km.Size.Y * 0.28, 0) * CFrame.Angles(0, 0, math.rad(180))
	km.Parent = pedestal
	exibida = km
else
	exibida = espadaDePecas(pedestal, PED * CFrame.new(0, 12.5, 0), 1.6)
end
-- aura e luz feitas no Roblox
local aura = Instance.new("ParticleEmitter")
aura.Color = ColorSequence.new(AZUL, Color3.new(1, 1, 1))
aura.LightEmission = 1
aura.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.6), NumberSequenceKeypoint.new(1, 0) })
aura.Transparency = NumberSequence.new(0.2, 1)
aura.Lifetime = NumberRange.new(0.8, 1.4)
aura.Rate = 30
aura.Speed = NumberRange.new(1, 3)
aura.SpreadAngle = Vector2.new(180, 180)
aura.Parent = exibida
local luz = Instance.new("PointLight")
luz.Color = AZUL
luz.Range = 22
luz.Brightness = 3
luz.Parent = exibida
local placa = Instance.new("BillboardGui")
placa.Size = UDim2.fromOffset(260, 46)
placa.StudsOffset = Vector3.new(0, 9, 0)
placa.Parent = exibida
local tp = Instance.new("TextLabel")
tp.Size = UDim2.fromScale(1, 1)
tp.BackgroundTransparency = 1
tp.Font = Enum.Font.FredokaOne
tp.TextScaled = true
tp.TextColor3 = Color3.fromRGB(180, 220, 255)
tp.TextStrokeTransparency = 0.3
tp.Text = "KATANA LENDÁRIA • " .. PODER_KATANA .. "+"
tp.Parent = placa
pedestal.Parent = workspace

-- a espada aparece na mão de quem já puxou (cópia leve, só visual)
empunhar = function(ch: Model)
	local mao = ch:FindFirstChild("RightHand") or ch:FindFirstChild("Right Arm")
	if not mao or not mao:IsA("BasePart") or ch:FindFirstChild("KatanaNaMao") then
		return
	end
	local m = Instance.new("Model")
	m.Name = "KatanaNaMao"
	local base = mao.CFrame
		* CFrame.new(0, -mao.Size.Y / 2, 0)
		* CFrame.Angles(math.rad(-90), 0, 0)
		* CFrame.new(0, 0.6, 0)
		* CFrame.Angles(0, 0, math.rad(180))
	local guarda: BasePart
	local k = malha("Katana")
	if k then
		k.Size *= 4.2 / k.Size.Y
		k.CFrame = base
		k.Parent = m
		guarda = k
	else
		guarda = espadaDePecas(m, base, 0.7)
	end
	for _, p in m:GetDescendants() do
		if p:IsA("BasePart") then
			p.Anchored, p.CanCollide, p.Massless = false, false, true
			if p ~= guarda then
				local w = Instance.new("WeldConstraint")
				w.Part0, w.Part1 = guarda, p
				w.Parent = p
			end
		end
	end
	local w = Instance.new("WeldConstraint")
	w.Part0, w.Part1 = mao, guarda
	w.Parent = guarda
	m.Parent = ch
end

local prompt = Instance.new("ProximityPrompt")
prompt.ActionText = "Puxar a espada"
prompt.ObjectText = "Katana Lendária"
prompt.HoldDuration = 1.2
prompt.MaxActivationDistance = 16
prompt.RequiresLineOfSight = false
prompt.Parent = exibida
local Aviso = Instance.new("RemoteEvent")
Aviso.Name = "AvisoKatana"
Aviso.Parent = RS
prompt.Triggered:Connect(function(plr)
	local d = dados[plr]
	if not d or not plr.Character then
		return
	end
	if d.poder < PODER_KATANA then
		Aviso:FireClient(plr, PODER_KATANA)
		return
	end
	if not d.katana then
		d.katana = true
		plr:SetAttribute("Katana", true)
		VFX.golpe(exibida.Position, AZUL, 1)
	end
	empunhar(plr.Character)
end)

local CorteEv = Instance.new("RemoteEvent")
CorteEv.Name = "Corte"
CorteEv.Parent = RS
local ultimoCorte: { [Player]: number } = {}
CorteEv.OnServerEvent:Connect(function(plr)
	local d, ch = dados[plr], plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	if
		not d
		or not d.katana
		or not raiz
		or (ch :: Model):GetAttribute("Caido")
		or os.clock() - (ultimoCorte[plr] or 0) < 1.1
	then
		return
	end
	ultimoCorte[plr] = os.clock()
	local raio = 16 + math.min(d.poder, 30) * 0.3
	VFX.corte(raiz.CFrame, AZUL, raio)
	local alvos: { Model } = {}
	for _, p in Players:GetPlayers() do
		if p ~= plr and p.Character then
			table.insert(alvos, p.Character)
		end
	end
	for _, b in bonecos:GetChildren() do
		table.insert(alvos, b :: Model)
	end
	local n = 0
	for _, m in alvos do
		local r = m:FindFirstChild("HumanoidRootPart")
		if r and r:IsA("BasePart") then
			local para = r.Position - raiz.Position
			-- só quem está na frente (cone de uns 140 graus) e dentro do alcance
			if para.Magnitude < raio and raiz.CFrame.LookVector:Dot(para.Unit) > 0.35 then
				if derrubar(m, para.Unit * 70 + Vector3.new(0, 45, 0)) then
					n += 1
				end
			end
		end
	end
	if n > 0 then
		d.nocautes += n
		d.moedas += math.floor(n * (6 + d.poder * 2) * mult(plr))
		enviar(plr)
	end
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
		if not plr:GetAttribute("SemSave_" .. script.Name) then
			pcall(function()
				gravar(Store, "u" .. plr.UserId, d)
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
	local d: Dados = { moedas = 0, poder = 1, nocautes = 0 }
	if type(v) == "table" then
		d.moedas, d.poder, d.nocautes =
			tonumber(v.moedas) or 0, math.max(1, tonumber(v.poder) or 1), tonumber(v.nocautes) or 0
		d.katana = v.katana == true
	end
	dados[plr] = d
	plr:SetAttribute("Katana", d.katana == true)
	plr.CharacterAdded:Connect(function(ch)
		if d.katana then
			task.wait(0.5)
			empunhar(ch)
		end
	end)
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

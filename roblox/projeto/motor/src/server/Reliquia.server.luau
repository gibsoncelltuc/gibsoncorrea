--!strict
-- RELÍQUIA NO PEDESTAL (do reel "da foto para espada", de yorusdevs): um objeto lendário gira sobre um pedestal
-- perto do início. Depois do 1º renascimento, o jogador segura E para pegar: a relíquia vai para a mão dele
-- (fica salva) e a renda sobe 50% para sempre. Cada jogo tem a sua relíquia.
-- Os modelos do Blender (ReplicatedStorage/VFXMeshes: Katana, Pedestal) são usados se existirem; sem eles,
-- tudo é montado com peças. O brilho e a aura são efeitos do Roblox, nunca do modelo.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local DSS = game:GetService("DataStoreService")
local RunService = game:GetService("RunService")

local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local BONUS = 1.5

local RELIQUIAS = {
	CrieUmBicho = { pt = "Presa do Alfa", en = "Alpha Fang", cor = Color3.fromRGB(255, 200, 80) },
	Pescaria = { pt = "Tridente do Kraken", en = "Kraken Trident", cor = Color3.fromRGB(80, 220, 255) },
	MaisUmAnime = { pt = "Katana Lendária", en = "Legendary Katana", cor = Color3.fromRGB(90, 170, 255) },
	Mercadinho = { pt = "Espátula de Ouro", en = "Golden Spatula", cor = Color3.fromRGB(255, 215, 90) },
}
local R = RELIQUIAS[Cfg.Id] or RELIQUIAS.CrieUmBicho

local ok, Store = pcall(function()
	return DSS:GetDataStore("reliquia_v1_" .. Cfg.Id)
end)
local function gravar(chave: string, valor: any)
	for tentativa = 1, 3 do
		if pcall(function()
			Store:UpdateAsync(chave, function()
				return valor
			end)
		end) then
			return
		end
		task.wait(2 ^ tentativa + math.random())
	end
end

local function malha(nome: string): BasePart?
	local pasta = RS:FindFirstChild("VFXMeshes")
	local m = pasta and pasta:FindFirstChild(nome)
	return if m and m:IsA("BasePart") then m:Clone() else nil
end
local function peca(
	pai: Instance,
	forma: Enum.PartType,
	tam: Vector3,
	cf: CFrame,
	cor: Color3,
	mat: Enum.Material
): Part
	local p = Instance.new("Part")
	p.Shape, p.Size, p.CFrame, p.Color, p.Material = forma, tam, cf, cor, mat
	p.Anchored, p.CanCollide = true, false
	p.Parent = pai
	return p
end

-- monta a relíquia com o cabo em "base" e a ponta para +Y; devolve a peça do cabo (a que vai na mão)
local OURO, METAL = Color3.fromRGB(230, 180, 60), Enum.Material.Metal
local function montar(pai: Instance, base: CFrame, e: number): BasePart
	local cabo = peca(
		pai,
		Enum.PartType.Block,
		Vector3.new(0.3, 1.8, 0.3) * e,
		base,
		Color3.fromRGB(70, 45, 30),
		Enum.Material.Wood
	)
	if Cfg.Id == "MaisUmAnime" then
		local k = malha("Katana")
		if k then
			k.Size *= 5.6 * e / k.Size.Y
			k.CFrame = base * CFrame.new(0, k.Size.Y * 0.32, 0)
			k.Anchored, k.CanCollide = true, false
			k.Parent = pai
			cabo.Transparency = 1
		else
			cabo.Color = Color3.fromRGB(25, 35, 90)
			peca(
				pai,
				Enum.PartType.Cylinder,
				Vector3.new(0.12, 0.9, 0.9) * e,
				base * CFrame.new(0, 0.95 * e, 0) * CFrame.Angles(0, 0, math.rad(90)),
				OURO,
				METAL
			)
			peca(
				pai,
				Enum.PartType.Block,
				Vector3.new(0.4, 4.2, 0.1) * e,
				base * CFrame.new(0, 3.1 * e, 0),
				Color3.fromRGB(215, 225, 240),
				METAL
			)
		end
	elseif Cfg.Id == "Pescaria" then
		cabo.Size = Vector3.new(0.25, 4, 0.25) * e
		cabo.CFrame = base * CFrame.new(0, 1.1 * e, 0)
		peca(pai, Enum.PartType.Block, Vector3.new(1.6, 0.25, 0.25) * e, base * CFrame.new(0, 3.1 * e, 0), R.cor, METAL)
		for _, x in { -0.7, 0, 0.7 } do
			peca(
				pai,
				Enum.PartType.Block,
				Vector3.new(0.18, if x == 0 then 1.6 else 1.2, 0.18) * e,
				base * CFrame.new(x * e, (if x == 0 then 4 else 3.8) * e, 0),
				R.cor,
				METAL
			)
		end
	elseif Cfg.Id == "Mercadinho" then
		peca(pai, Enum.PartType.Block, Vector3.new(1.4, 1.6, 0.12) * e, base * CFrame.new(0, 1.8 * e, 0), R.cor, METAL)
	else -- presa: dente grande e curvo de ouro
		cabo.Transparency = 1
		for i = 0, 4 do
			local t = i / 4
			peca(
				pai,
				Enum.PartType.Ball,
				Vector3.one * (1.1 - t * 0.85) * e,
				base * CFrame.new(t * t * 0.8 * e, (0.3 + t * 2.6) * e, 0),
				R.cor,
				METAL
			)
		end
	end
	return cabo
end

-- pedestal
local CENTRO = CFrame.new(0, 0, -42)
local ped = Instance.new("Model")
ped.Name = "PedestalReliquia"
local pm = malha("Pedestal")
if pm then
	pm.Anchored = true
	pm.Size *= 4 / pm.Size.Y
	pm.CFrame = CENTRO * CFrame.new(0, pm.Size.Y / 2, 0)
	pm.Parent = ped
else
	for i, r in { 8, 6.5, 5 } do
		peca(
			ped,
			Enum.PartType.Cylinder,
			Vector3.new(1.2, r * 2, r * 2),
			CENTRO * CFrame.new(0, 0.6 + (i - 1) * 1.2, 0) * CFrame.Angles(0, 0, math.rad(90)),
			Color3.fromRGB(230, 232, 240),
			Enum.Material.Marble
		).CanCollide =
			true
	end
	for k = 0, 3 do
		local a = math.rad(45 + k * 90)
		local pos = CENTRO * CFrame.new(math.cos(a) * 3.8, 0, math.sin(a) * 3.8)
		peca(
			ped,
			Enum.PartType.Cylinder,
			Vector3.new(7, 0.9, 0.9),
			pos * CFrame.new(0, 7, 0) * CFrame.Angles(0, 0, math.rad(90)),
			R.cor:Lerp(Color3.new(0, 0, 0.4), 0.4),
			Enum.Material.SmoothPlastic
		)
		peca(ped, Enum.PartType.Ball, Vector3.one * 1.2, pos * CFrame.new(0, 10.8, 0), OURO, METAL)
	end
end
ped.Parent = workspace

-- relíquia flutuando e girando, com aura e luz
local vitrine = Instance.new("Model")
vitrine.Name = "Reliquia"
local ALTO = CENTRO * CFrame.new(0, 6.5, 0)
local cabo = montar(vitrine, ALTO, 1.3)
vitrine.PrimaryPart = cabo
vitrine.Parent = ped
local aura = Instance.new("ParticleEmitter")
aura.Color = ColorSequence.new(R.cor, Color3.new(1, 1, 1))
aura.LightEmission = 1
aura.Size = NumberSequence.new(0.5, 0)
aura.Transparency = NumberSequence.new(0.2, 1)
aura.Lifetime = NumberRange.new(0.8, 1.4)
aura.Rate = 25
aura.Speed = NumberRange.new(1, 3)
aura.SpreadAngle = Vector2.new(180, 180)
aura.Parent = cabo
local luz = Instance.new("PointLight")
luz.Color, luz.Range, luz.Brightness = R.cor, 20, 3
luz.Parent = cabo
local placa = Instance.new("BillboardGui")
placa.Size = UDim2.fromOffset(260, 44)
placa.StudsOffset = Vector3.new(0, 7, 0)
placa.Parent = cabo
local tp = Instance.new("TextLabel")
tp.Size = UDim2.fromScale(1, 1)
tp.BackgroundTransparency = 1
tp.Font = Enum.Font.FredokaOne
tp.TextScaled = true
tp.TextColor3 = R.cor
tp.TextStrokeTransparency = 0.3
tp.Text = R.pt .. " / " .. R.en .. " • +50%"
tp.Parent = placa
local t0 = os.clock()
RunService.Heartbeat:Connect(function()
	local t = os.clock() - t0
	vitrine:PivotTo(ALTO * CFrame.new(0, math.sin(t * 1.6) * 0.6, 0) * CFrame.Angles(0, t * 0.9, 0))
end)

-- na mão do jogador
local function segurar(ch: Model)
	local mao = ch:WaitForChild("RightHand", 5) or ch:FindFirstChild("Right Arm")
	if not mao or not mao:IsA("BasePart") or ch:FindFirstChild("ReliquiaNaMao") then
		return
	end
	local m = Instance.new("Model")
	m.Name = "ReliquiaNaMao"
	local base = mao.CFrame * CFrame.new(0, -mao.Size.Y / 2, 0) * CFrame.Angles(math.rad(-90), 0, 0)
	local c = montar(m, base, 0.55)
	for _, p in m:GetDescendants() do
		if p:IsA("BasePart") then
			p.Anchored, p.CanCollide, p.Massless = false, false, true
			local w = Instance.new("WeldConstraint")
			w.Part0, w.Part1 = if p == c then mao else c, p
			w.Parent = p
		end
	end
	m.Parent = ch
end

local tem: { [Player]: boolean } = {}
local semSave: { [Player]: boolean } = {}
local function ativar(plr: Player)
	tem[plr] = true
	plr:SetAttribute("MultReliquia", BONUS)
	if plr.Character then
		task.spawn(segurar, plr.Character)
	end
end
Players.PlayerAdded:Connect(function(plr)
	plr.CharacterAdded:Connect(function(ch)
		if tem[plr] then
			segurar(ch)
		end
	end)
	if ok then
		local v
		local okCarga = pcall(function()
			v = Store:GetAsync("u" .. plr.UserId)
		end)
		semSave[plr] = not okCarga
		if v == true then
			ativar(plr)
		end
	end
end)
Players.PlayerRemoving:Connect(function(plr)
	tem[plr], semSave[plr] = nil, nil
end)

local Aviso = Instance.new("RemoteEvent")
Aviso.Name = "AvisoReliquia"
Aviso.Parent = RS
local prompt = Instance.new("ProximityPrompt")
prompt.ActionText = "Pegar / Take"
prompt.ObjectText = R.pt
prompt.HoldDuration = 1.2
prompt.MaxActivationDistance = 14
prompt.RequiresLineOfSight = false
prompt.Parent = cabo
prompt.Triggered:Connect(function(plr)
	if tem[plr] then
		return
	end
	local ls = plr:FindFirstChild("leaderstats")
	local rn = ls and ls:FindFirstChild(Cfg.Renascer.en)
	if not rn or (rn :: NumberValue).Value < 1 then
		Aviso:FireClient(
			plr,
			(
				if string.sub(plr.LocaleId, 1, 2) == "pt"
					then "Renasça 1 vez para pegar a " .. R.pt
					else "Rebirth once to take the " .. R.en
			)
		)
		return
	end
	ativar(plr)
	if ok and not semSave[plr] then
		task.spawn(gravar, "u" .. plr.UserId, true)
	end
end)

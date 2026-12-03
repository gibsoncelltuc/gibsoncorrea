--!strict
-- MUNDOS (mapas novos que se destravam), como fazem os simuladores do top 20: cada mundo novo pede mais
-- renascimentos, dá +25% de renda para sempre e tem baús que reaparecem a cada 10 minutos com horas de renda.
-- Os portais ficam perto do início. Cada jogo tem seus próprios temas. Mapas originais, feitos com peças.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SSS = game:GetService("ServerScriptService")
local TweenService = game:GetService("TweenService")

local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local Dar = SSS:WaitForChild("DarMinutos") :: BindableEvent

type Mundo = { pt: string, en: string, chao: Color3, detalhe: Color3, material: Enum.Material, pede: number }
local TEMAS: { [string]: { Mundo } } = {
	CrieUmBicho = {
		{
			pt = "Floresta Sombria",
			en = "Dark Forest",
			chao = Color3.fromRGB(40, 80, 45),
			detalhe = Color3.fromRGB(25, 50, 30),
			material = Enum.Material.Grass,
			pede = 1,
		},
		{
			pt = "Montanha Gelada",
			en = "Frozen Peak",
			chao = Color3.fromRGB(220, 235, 245),
			detalhe = Color3.fromRGB(150, 200, 235),
			material = Enum.Material.Snow,
			pede = 3,
		},
		{
			pt = "Vulcão do Alfa",
			en = "Alpha Volcano",
			chao = Color3.fromRGB(60, 35, 30),
			detalhe = Color3.fromRGB(255, 90, 30),
			material = Enum.Material.Basalt,
			pede = 6,
		},
	},
	Pescaria = {
		{
			pt = "Recife de Coral",
			en = "Coral Reef",
			chao = Color3.fromRGB(240, 220, 170),
			detalhe = Color3.fromRGB(255, 120, 140),
			material = Enum.Material.Sand,
			pede = 1,
		},
		{
			pt = "Mar Congelado",
			en = "Frozen Sea",
			chao = Color3.fromRGB(210, 235, 250),
			detalhe = Color3.fromRGB(120, 190, 240),
			material = Enum.Material.Ice,
			pede = 3,
		},
		{
			pt = "Fossa Abissal",
			en = "Abyss Trench",
			chao = Color3.fromRGB(20, 30, 60),
			detalhe = Color3.fromRGB(80, 255, 200),
			material = Enum.Material.Slate,
			pede = 6,
		},
	},
	MaisUmAnime = {
		{
			pt = "Vila Ninja",
			en = "Ninja Village",
			chao = Color3.fromRGB(120, 150, 90),
			detalhe = Color3.fromRGB(200, 60, 60),
			material = Enum.Material.Grass,
			pede = 1,
		},
		{
			pt = "Templo das Cerejeiras",
			en = "Sakura Temple",
			chao = Color3.fromRGB(235, 200, 215),
			detalhe = Color3.fromRGB(255, 150, 190),
			material = Enum.Material.SmoothPlastic,
			pede = 3,
		},
		{
			pt = "Dimensão da Aura",
			en = "Aura Dimension",
			chao = Color3.fromRGB(40, 20, 70),
			detalhe = Color3.fromRGB(180, 90, 255),
			material = Enum.Material.Glass,
			pede = 6,
		},
	},
	Mercadinho = {
		{
			pt = "Feira da Praia",
			en = "Beach Market",
			chao = Color3.fromRGB(240, 220, 170),
			detalhe = Color3.fromRGB(255, 170, 60),
			material = Enum.Material.Sand,
			pede = 1,
		},
		{
			pt = "Centro da Cidade",
			en = "Downtown",
			chao = Color3.fromRGB(120, 120, 130),
			detalhe = Color3.fromRGB(80, 170, 255),
			material = Enum.Material.Concrete,
			pede = 3,
		},
		{
			pt = "Shopping de Ouro",
			en = "Golden Mall",
			chao = Color3.fromRGB(245, 235, 210),
			detalhe = Color3.fromRGB(255, 200, 60),
			material = Enum.Material.Marble,
			pede = 6,
		},
	},
}
local MUNDOS = TEMAS[Cfg.Id] or TEMAS.CrieUmBicho
local BONUS = 0.25
local BAU_MINUTOS = { 30, 60, 120 } -- minutos de renda por baú, por mundo
local BAU_ESPERA = 600

local function peca(
	pai: Instance,
	tam: Vector3,
	cf: CFrame,
	cor: Color3,
	mat: Enum.Material,
	forma: Enum.PartType?
): Part
	local p = Instance.new("Part")
	p.Anchored = true
	p.Size, p.CFrame, p.Color, p.Material = tam, cf, cor, mat
	p.Shape = forma or Enum.PartType.Block
	p.Parent = pai
	return p
end
local function placa(pai: BasePart, txt: string, cor: Color3, altura: number)
	local b = Instance.new("BillboardGui")
	b.Size = UDim2.fromOffset(280, 60)
	b.StudsOffset = Vector3.new(0, altura, 0)
	b.MaxDistance = 250
	b.Parent = pai
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = cor
	t.TextStrokeTransparency = 0.2
	t.Text = txt
	t.Parent = b
	return t
end

local function nivelDe(plr: Player): number
	local ls = plr:FindFirstChild("leaderstats")
	local v = ls and ls:FindFirstChild(Cfg.Renascer.en)
	return if v then (v :: NumberValue).Value else 0
end

-- cada mundo é uma ilha longe do mapa principal, com árvores/pilares/rochas no tema, baús e portal de volta
local chegadas: { CFrame } = {}
local pasta = Instance.new("Folder")
pasta.Name = "Mundos"
pasta.Parent = workspace
local rng = Random.new(7)
for i, m in MUNDOS do
	local c = CFrame.new(i * 1500, 0, 0)
	chegadas[i] = c * CFrame.new(0, 4, 0)
	local mp = Instance.new("Model")
	mp.Name = m.pt
	peca(mp, Vector3.new(420, 4, 420), c * CFrame.new(0, -2, 0), m.chao, m.material)
	for _ = 1, 60 do -- enfeites espalhados: troncos com copa, pilares ou cristais conforme o tema
		local x, z = rng:NextNumber(-190, 190), rng:NextNumber(-190, 190)
		if math.abs(x) < 30 and math.abs(z) < 30 then
			continue
		end
		local h = rng:NextNumber(10, 26)
		local base = c * CFrame.new(x, 0, z)
		peca(
			mp,
			Vector3.new(2.5, h, 2.5),
			base * CFrame.new(0, h / 2, 0),
			m.chao:Lerp(Color3.new(0, 0, 0), 0.45),
			Enum.Material.Wood
		)
		local topo = peca(
			mp,
			Vector3.one * rng:NextNumber(8, 14),
			base * CFrame.new(0, h + 3, 0),
			m.detalhe,
			Enum.Material.SmoothPlastic,
			Enum.PartType.Ball
		)
		if i == #MUNDOS then
			topo.Material = Enum.Material.Neon
		end
	end
	-- portal de volta
	local volta =
		peca(mp, Vector3.new(10, 14, 1), c * CFrame.new(0, 7, 24), Color3.fromRGB(120, 200, 255), Enum.Material.Neon)
	volta.Transparency = 0.3
	volta.CanCollide = false
	placa(volta, "Voltar / Back", Color3.new(1, 1, 1), 9)
	volta.Touched:Connect(function(h)
		local plr = Players:GetPlayerFromCharacter(h.Parent)
		if plr and plr.Character and not plr.Character:GetAttribute("Teleportando") then
			plr.Character:SetAttribute("Teleportando", true)
			plr.Character:PivotTo(CFrame.new(0, 5, 0))
			task.delay(1, function()
				if plr.Character then
					plr.Character:SetAttribute("Teleportando", nil)
				end
			end)
		end
	end)
	-- baús: um por jogador a cada 10 minutos (cada um vê o seu próprio tempo)
	for k = 1, 5 do
		local a = k / 5 * math.pi * 2
		local bau = peca(
			mp,
			Vector3.new(4, 3, 3),
			c * CFrame.new(math.cos(a) * 120, 1.5, math.sin(a) * 120),
			Color3.fromRGB(150, 95, 40),
			Enum.Material.WoodPlanks
		)
		local tampa = peca(
			mp,
			Vector3.new(4.2, 1, 3.2),
			bau.CFrame * CFrame.new(0, 2, 0),
			Color3.fromRGB(230, 180, 60),
			Enum.Material.Metal
		)
		local luz = Instance.new("PointLight")
		luz.Color, luz.Range, luz.Brightness = Color3.fromRGB(255, 210, 90), 14, 2
		luz.Parent = tampa
		placa(bau, "+" .. BAU_MINUTOS[i] .. " min", Color3.fromRGB(255, 230, 120), 4)
		local pegou: { [Player]: number } = {}
		local pp = Instance.new("ProximityPrompt")
		pp.ActionText = "Abrir / Open"
		pp.ObjectText = "Baú / Chest"
		pp.HoldDuration = 0.6
		pp.Parent = bau
		pp.Triggered:Connect(function(plr)
			if os.time() - (pegou[plr] or 0) < BAU_ESPERA then
				return
			end
			pegou[plr] = os.time()
			Dar:Fire(plr, BAU_MINUTOS[i])
			local t = TweenService:Create(
				tampa,
				TweenInfo.new(0.25, Enum.EasingStyle.Back),
				{ CFrame = tampa.CFrame * CFrame.new(0, 0.8, -1) * CFrame.Angles(math.rad(-60), 0, 0) }
			)
			t:Play()
			task.delay(1.2, function()
				TweenService:Create(tampa, TweenInfo.new(0.3), { CFrame = bau.CFrame * CFrame.new(0, 2, 0) }):Play()
			end)
		end)
		Players.PlayerRemoving:Connect(function(plr)
			pegou[plr] = nil
		end)
	end
	mp.Parent = pasta
end

-- portais no mapa principal, em arco atrás do início
for i, m in MUNDOS do
	local x = (i - (#MUNDOS + 1) / 2) * 18
	local cf = CFrame.new(x, 0, 30)
	local moldura = Instance.new("Model")
	moldura.Name = "Portal_" .. i
	peca(moldura, Vector3.new(2, 16, 2), cf * CFrame.new(-6, 8, 0), m.detalhe, Enum.Material.Marble)
	peca(moldura, Vector3.new(2, 16, 2), cf * CFrame.new(6, 8, 0), m.detalhe, Enum.Material.Marble)
	peca(moldura, Vector3.new(14, 2, 2), cf * CFrame.new(0, 17, 0), m.detalhe, Enum.Material.Marble)
	local veu = peca(moldura, Vector3.new(10, 15, 0.6), cf * CFrame.new(0, 8.5, 0), m.detalhe, Enum.Material.Neon)
	veu.Transparency = 0.35
	veu.CanCollide = false
	local brilho = Instance.new("ParticleEmitter")
	brilho.Color = ColorSequence.new(m.detalhe, Color3.new(1, 1, 1))
	brilho.LightEmission = 1
	brilho.Size = NumberSequence.new(0.5, 0)
	brilho.Rate = 20
	brilho.Speed = NumberRange.new(1, 3)
	brilho.Lifetime = NumberRange.new(1, 2)
	brilho.Parent = veu
	placa(veu, m.pt .. " / " .. m.en .. "\n🔒 " .. m.pede .. " renasc. • +25%", Color3.new(1, 1, 1), 11)
	veu.Touched:Connect(function(h)
		local plr = Players:GetPlayerFromCharacter(h.Parent)
		local ch = plr and plr.Character
		if not plr or not ch or ch:GetAttribute("Teleportando") then
			return
		end
		ch:SetAttribute("Teleportando", true)
		task.delay(1.5, function()
			ch:SetAttribute("Teleportando", nil)
		end)
		if nivelDe(plr) < m.pede then
			local Aviso = RS:FindFirstChild("AvisoReliquia") :: RemoteEvent?
			if Aviso then
				Aviso:FireClient(
					plr,
					if string.sub(plr.LocaleId, 1, 2) == "pt"
						then "Precisa de " .. m.pede .. " renascimentos para " .. m.pt
						else "You need " .. m.pede .. " rebirths for " .. m.en
				)
			end
			return
		end
		ch:PivotTo(chegadas[i])
	end)
	moldura.Parent = pasta
end

-- bônus permanente de renda: +25% por mundo destravado (conta direto dos renascimentos, nada novo para salvar)
local function atualizar(plr: Player)
	local n = 0
	for _, m in MUNDOS do
		if nivelDe(plr) >= m.pede then
			n += 1
		end
	end
	plr:SetAttribute("MultMundo", 1 + n * BONUS)
end
Players.PlayerAdded:Connect(function(plr)
	local ls = plr:WaitForChild("leaderstats", 30)
	local v = ls and ls:WaitForChild(Cfg.Renascer.en, 10)
	if v then
		atualizar(plr)(v :: NumberValue).Changed:Connect(function()
			atualizar(plr)
		end)
	end
end)

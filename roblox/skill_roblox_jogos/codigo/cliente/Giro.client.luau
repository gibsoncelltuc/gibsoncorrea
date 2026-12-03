--!strict
-- Tela da ROLETA: fita de prêmios que corre e desacelera até o prêmio sorteado pelo servidor.
-- Raro e Épico: clarão e cartão pulando. Lendário e Mítico: cena de cinema (tela tinge, faixas pretas,
-- câmera girando, serpente de luz saindo do chão, raio de luz e o nome do prêmio gigante).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local RunService = game:GetService("RunService")
local Lighting = game:GetService("Lighting")
local MPS = game:GetService("MarketplaceService")

local plr = Players.LocalPlayer
local Giro = RS:WaitForChild("Giro") :: RemoteFunction
local EstadoGiro = RS:WaitForChild("EstadoGiro") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local RAR = {
	["Comum"] = { cor = Color3.fromRGB(170, 180, 195), en = "Common" },
	["Incomum"] = { cor = Color3.fromRGB(90, 210, 110), en = "Uncommon" },
	["Raro"] = { cor = Color3.fromRGB(70, 160, 255), en = "Rare" },
	["Épico"] = { cor = Color3.fromRGB(180, 90, 255), en = "Epic" },
	["Lendário"] = { cor = Color3.fromRGB(255, 80, 40), en = "Legendary" },
	["Mítico"] = { cor = Color3.fromRGB(255, 220, 90), en = "Mythic" },
}
local function nomeRar(r: string): string
	return if PT then string.upper(r) else string.upper(RAR[r].en)
end

local gui = Instance.new("ScreenGui")
gui.Name = "Roleta"
gui.ResetOnSpawn = false
gui.DisplayOrder = 20
gui.IgnoreGuiInset = true
gui.Parent = plr:WaitForChild("PlayerGui")

local function cantos(o: Instance, r: number)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, r)
	c.Parent = o
end
local function borda(o: Instance, cor: Color3, g: number)
	local s = Instance.new("UIStroke")
	s.Color, s.Thickness = cor, g
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	s.Parent = o
	return s
end
local function texto(pai: Instance, t: string, tam: number, cor: Color3?): TextLabel
	local l = Instance.new("TextLabel")
	l.BackgroundTransparency = 1
	l.Font = Enum.Font.FredokaOne
	l.TextSize = tam
	l.TextColor3 = cor or Color3.new(1, 1, 1)
	l.TextStrokeTransparency = 0.4
	l.Text = t
	l.Parent = pai
	return l
end

-- botão de abrir (canto de cima, à esquerda)
local abrir = Instance.new("TextButton")
abrir.Position = UDim2.new(0, 12, 0, 64)
abrir.Size = UDim2.fromOffset(120, 46)
abrir.BackgroundColor3 = Color3.fromRGB(255, 70, 90)
abrir.Font = Enum.Font.FredokaOne
abrir.TextSize = 20
abrir.TextColor3 = Color3.new(1, 1, 1)
abrir.Text = if PT then "GIRAR" else "SPIN"
abrir.Parent = gui
cantos(abrir, 14)
borda(abrir, Color3.fromRGB(120, 20, 40), 2)
local selo = texto(abrir, "", 14, Color3.fromRGB(255, 240, 120))
selo.AnchorPoint = Vector2.new(1, 0)
selo.Position = UDim2.new(1, 6, 0, -10)
selo.Size = UDim2.fromOffset(60, 18)

-- painel
local painel = Instance.new("Frame")
painel.AnchorPoint = Vector2.new(0.5, 0.5)
painel.Position = UDim2.fromScale(0.5, 0.5)
painel.Size = UDim2.new(0.92, 0, 0, 330)
painel.BackgroundColor3 = Color3.fromRGB(22, 24, 36)
painel.Visible = false
painel.Parent = gui
cantos(painel, 18)
borda(painel, Color3.fromRGB(255, 70, 90), 3)
local lim = Instance.new("UISizeConstraint")
lim.MaxSize = Vector2.new(640, 330)
lim.Parent = painel
local titulo = texto(painel, if PT then "ROLETA DA SORTE" else "LUCKY SPIN", 30, Color3.fromRGB(255, 220, 90))
titulo.Size = UDim2.new(1, 0, 0, 44)
local fechar = Instance.new("TextButton")
fechar.AnchorPoint = Vector2.new(1, 0)
fechar.Position = UDim2.new(1, -8, 0, 8)
fechar.Size = UDim2.fromOffset(36, 36)
fechar.BackgroundColor3 = Color3.fromRGB(60, 64, 84)
fechar.Text = "X"
fechar.Font = Enum.Font.FredokaOne
fechar.TextSize = 20
fechar.TextColor3 = Color3.new(1, 1, 1)
fechar.Parent = painel
cantos(fechar, 10)

local janela = Instance.new("Frame")
janela.Position = UDim2.new(0, 12, 0, 54)
janela.Size = UDim2.new(1, -24, 0, 130)
janela.BackgroundColor3 = Color3.fromRGB(12, 13, 20)
janela.ClipsDescendants = true
janela.Parent = painel
cantos(janela, 12)
local fita = Instance.new("Frame")
fita.BackgroundTransparency = 1
fita.Size = UDim2.new(0, 0, 1, 0)
fita.Parent = janela
local agulha = Instance.new("Frame")
agulha.AnchorPoint = Vector2.new(0.5, 0)
agulha.Position = UDim2.fromScale(0.5, 0)
agulha.Size = UDim2.new(0, 4, 1, 0)
agulha.BackgroundColor3 = Color3.fromRGB(255, 230, 90)
agulha.ZIndex = 5
agulha.Parent = janela

local info = texto(painel, "", 18)
info.Position = UDim2.new(0, 0, 0, 190)
info.Size = UDim2.new(1, 0, 0, 24)
local girar = Instance.new("TextButton")
girar.AnchorPoint = Vector2.new(0.5, 0)
girar.Position = UDim2.new(0.5, -80, 0, 220)
girar.Size = UDim2.fromOffset(150, 48)
girar.BackgroundColor3 = Color3.fromRGB(76, 175, 80)
girar.Font = Enum.Font.FredokaOne
girar.TextSize = 22
girar.TextColor3 = Color3.new(1, 1, 1)
girar.Text = if PT then "GIRAR!" else "SPIN!"
girar.Parent = painel
cantos(girar, 12)
local comprar = girar:Clone()
comprar.Position = UDim2.new(0.5, 80, 0, 220)
comprar.BackgroundColor3 = Color3.fromRGB(0, 170, 255)
comprar.TextSize = 18
comprar.Text = if PT then "+3 GIROS (R$)" else "+3 SPINS (R$)"
comprar.Parent = painel
local auras = Instance.new("Frame")
auras.Position = UDim2.new(0, 12, 0, 278)
auras.Size = UDim2.new(1, -24, 0, 40)
auras.BackgroundTransparency = 1
auras.Parent = painel
local la = Instance.new("UIListLayout")
la.FillDirection = Enum.FillDirection.Horizontal
la.Padding = UDim.new(0, 6)
la.HorizontalAlignment = Enum.HorizontalAlignment.Center
la.Parent = auras

local estado: any = nil
local girando = false
local NOMES_AURA = {
	rastroAzul = { "Rastro Azul", "Blue Trail" },
	gelo = { "Gelo", "Frost" },
	raio = { "Raio", "Thunder" },
	fogo = { "Fogo", "Fire" },
	celestial = { "Celestial", "Celestial" },
}
local function desenharAuras()
	for _, c in auras:GetChildren() do
		if c:IsA("TextButton") then
			c:Destroy()
		end
	end
	if not estado then
		return
	end
	local lista = { "" }
	for _, a in estado.auras do
		table.insert(lista, a)
	end
	for _, a in lista do
		local b = Instance.new("TextButton")
		b.Size = UDim2.fromOffset(96, 34)
		b.BackgroundColor3 = if estado.ativa == a or (a == "" and not estado.ativa)
			then Color3.fromRGB(255, 160, 40)
			else Color3.fromRGB(50, 54, 74)
		b.Font = Enum.Font.FredokaOne
		b.TextSize = 14
		b.TextColor3 = Color3.new(1, 1, 1)
		b.Text = if a == "" then (if PT then "Sem aura" else "No aura") else NOMES_AURA[a][if PT then 1 else 2]
		b.Parent = auras
		cantos(b, 10)
		b.Activated:Connect(function()
			estado = Giro:InvokeServer("vestir", a) or estado
			desenharAuras()
		end)
	end
end
local function atualizar()
	if not estado then
		return
	end
	local falta = estado.prox - (estado.agora + (os.clock() - (estado._t or os.clock())))
	local gratis = falta <= 0
	selo.Text = if gratis
		then (if PT then "GRÁTIS" else "FREE")
		elseif estado.giros > 0 then "x" .. estado.giros
		else ""
	local h, m = math.floor(falta / 3600), math.floor(falta % 3600 / 60)
	info.Text = (
		if gratis
			then (if PT then "Giro grátis pronto!" else "Free spin ready!")
			else (if PT then "Grátis em " else "Free in ") .. h .. "h" .. string.format("%02d", m) .. "m"
	)
		.. "   •   "
		.. (if PT then "Giros: " else "Spins: ")
		.. estado.giros
		.. "   •   "
		.. (if PT then "Lendário garantido em " else "Legendary guaranteed in ")
		.. (estado.garantia - estado.pity)
	comprar.Visible = estado.produto ~= 0
	girar.BackgroundColor3 = if (gratis or estado.giros > 0) and not girando
		then Color3.fromRGB(76, 175, 80)
		else Color3.fromRGB(96, 104, 122)
end
local function receber(e: any)
	if e then
		estado = e
		estado._t = os.clock()
		atualizar()
		desenharAuras()
	end
end
EstadoGiro.OnClientEvent:Connect(receber)
task.spawn(function()
	receber(Giro:InvokeServer("info"))
	while true do
		task.wait(1)
		atualizar()
	end
end)

-- cartões da fita
local LARG, ESP = 104, 8
local function cartao(p: any, i: number): Frame
	local r = RAR[p.rar]
	local f = Instance.new("Frame")
	f.Position = UDim2.fromOffset((i - 1) * (LARG + ESP), 8)
	f.Size = UDim2.fromOffset(LARG, 114)
	f.BackgroundColor3 = r.cor:Lerp(Color3.new(0, 0, 0), 0.65)
	f.Parent = fita
	cantos(f, 10)
	borda(f, r.cor, 3)
	local g = Instance.new("UIGradient")
	g.Rotation = 90
	g.Color = ColorSequence.new(Color3.new(1, 1, 1), r.cor)
	g.Parent = f
	local icone = Instance.new("Frame")
	icone.AnchorPoint = Vector2.new(0.5, 0)
	icone.Position = UDim2.new(0.5, 0, 0, 10)
	icone.Size = UDim2.fromOffset(44, 44)
	icone.Rotation = 45
	icone.BackgroundColor3 = r.cor
	icone.Parent = f
	cantos(icone, 8)
	local n = texto(f, if PT then p.pt else p.en, 14)
	n.Position = UDim2.new(0, 4, 0, 60)
	n.Size = UDim2.new(1, -8, 0, 32)
	n.TextWrapped = true
	local rr = texto(f, nomeRar(p.rar), 11, r.cor:Lerp(Color3.new(1, 1, 1), 0.4))
	rr.Position = UDim2.new(0, 0, 1, -20)
	rr.Size = UDim2.new(1, 0, 0, 16)
	return f
end

local function sortearVisual(lista: any): any
	local total = 0
	for _, p in lista do
		total += if p.rar == "Comum" then p.peso else p.peso * 2.5 -- a fita mostra mais raros que a chance real (só visual)
	end
	local r = math.random() * total
	for _, p in lista do
		r -= if p.rar == "Comum" then p.peso else p.peso * 2.5
		if r <= 0 then
			return p
		end
	end
	return lista[1]
end

-- ---------- efeitos de revelação ----------
local function clarao(cor: Color3, forca: number)
	local f = Instance.new("Frame")
	f.Size = UDim2.fromScale(1, 1)
	f.BackgroundColor3 = cor
	f.BackgroundTransparency = 1 - forca
	f.ZIndex = 50
	f.Parent = gui
	TweenService:Create(f, TweenInfo.new(0.6), { BackgroundTransparency = 1 }):Play()
	task.delay(0.7, function()
		f:Destroy()
	end)
end

local function cartaoGrande(p: any, dur: number)
	local r = RAR[p.rar]
	local f = Instance.new("Frame")
	f.AnchorPoint = Vector2.new(0.5, 0.5)
	f.Position = UDim2.fromScale(0.5, 0.42)
	f.Size = UDim2.fromOffset(520, 170)
	f.BackgroundTransparency = 1
	f.ZIndex = 60
	f.Parent = gui
	local esc = Instance.new("UIScale")
	esc.Scale = 3
	esc.Parent = f
	local a = texto(f, nomeRar(p.rar), 34, r.cor)
	a.Size = UDim2.new(1, 0, 0, 44)
	a.ZIndex = 61
	a.TextStrokeTransparency = 0
	local b = texto(f, string.upper(if PT then p.pt else p.en), 58, Color3.new(1, 1, 1))
	b.Position = UDim2.fromOffset(0, 46)
	b.Size = UDim2.new(1, 0, 0, 80)
	b.ZIndex = 61
	b.TextStrokeTransparency = 0
	local g = Instance.new("UIGradient")
	g.Color = ColorSequence.new(Color3.new(1, 1, 1), r.cor)
	g.Rotation = 90
	g.Parent = b
	TweenService:Create(esc, TweenInfo.new(0.45, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
	task.delay(dur, function()
		TweenService:Create(esc, TweenInfo.new(0.3), { Scale = 0.2 }):Play()
		TweenService:Create(a, TweenInfo.new(0.3), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
		TweenService:Create(b, TweenInfo.new(0.3), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
		task.delay(0.35, function()
			f:Destroy()
		end)
	end)
end

-- cena de cinema: dura uns 6,5 segundos
local function cinema(p: any)
	local r = RAR[p.rar]
	local cor = r.cor
	local ch = plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not raiz then
		clarao(cor, 0.8)
		cartaoGrande(p, 2.5)
		return
	end
	local cam = workspace.CurrentCamera
	local centro = raiz.Position - Vector3.new(0, 3, 0)
	-- tela tinge e escurece
	local cc = Instance.new("ColorCorrectionEffect")
	cc.Name = "RoletaCinema"
	cc.Parent = Lighting
	TweenService:Create(cc, TweenInfo.new(0.6), {
		TintColor = Color3.new(1, 1, 1):Lerp(cor, 0.55),
		Contrast = 0.35,
		Brightness = -0.12,
		Saturation = 0.3,
	}):Play()
	-- faixas pretas de cinema
	local faixas = {}
	for _, cima in { true, false } do
		local f = Instance.new("Frame")
		f.AnchorPoint = Vector2.new(0, if cima then 0 else 1)
		f.Position = UDim2.fromScale(0, if cima then 0 else 1)
		f.Size = UDim2.fromScale(1, 0)
		f.BackgroundColor3 = Color3.new(0, 0, 0)
		f.BorderSizePixel = 0
		f.ZIndex = 40
		f.Parent = gui
		TweenService:Create(f, TweenInfo.new(0.5), { Size = UDim2.fromScale(1, 0.12) }):Play()
		table.insert(faixas, f)
	end
	-- serpente de luz: cabeça sai do chão e sobe em espiral, o corpo segue o mesmo caminho
	local pasta = Instance.new("Folder")
	pasta.Name = "RoletaCinema"
	pasta.Parent = workspace
	local N = 30
	local gomos: { Part } = {}
	for i = 1, N do
		local g = Instance.new("Part")
		g.Shape = Enum.PartType.Ball
		g.Size = Vector3.one * (2.6 - i / N * 1.8)
		g.Material = Enum.Material.Neon
		g.Color = if i % 4 == 0 then Color3.new(1, 1, 1) else cor
		g.Anchored, g.CanCollide, g.CanQuery, g.CastShadow = true, false, false, false
		g.CFrame = CFrame.new(centro - Vector3.new(0, 20, 0))
		g.Parent = pasta
		gomos[i] = g
	end
	local luz = Instance.new("PointLight")
	luz.Color, luz.Range, luz.Brightness = cor, 40, 4
	luz.Parent = gomos[1]
	-- buraco no chão com faíscas e anel
	local buraco = Instance.new("Part")
	buraco.Anchored, buraco.CanCollide, buraco.CanQuery = true, false, false
	buraco.Transparency = 1
	buraco.Size = Vector3.one
	buraco.CFrame = CFrame.new(centro + Vector3.new(0, 0.3, 10))
	buraco.Parent = pasta
	local fa = Instance.new("ParticleEmitter")
	fa.Color = ColorSequence.new(cor, Color3.new(1, 1, 1))
	fa.LightEmission = 1
	fa.Size = NumberSequence.new(0.8, 0)
	fa.Lifetime = NumberRange.new(0.6, 1.2)
	fa.Speed = NumberRange.new(12, 26)
	fa.SpreadAngle = Vector2.new(35, 35)
	fa.Acceleration = Vector3.new(0, -20, 0)
	fa.Rate = 0
	fa.Parent = buraco
	local anel = Instance.new("Part")
	anel.Shape = Enum.PartType.Cylinder
	anel.Material = Enum.Material.Neon
	anel.Color = cor
	anel.Anchored, anel.CanCollide, anel.CanQuery = true, false, false
	anel.Size = Vector3.new(0.3, 2, 2)
	anel.CFrame = buraco.CFrame * CFrame.Angles(0, 0, math.rad(90))
	anel.Transparency = 0.2
	anel.Parent = pasta

	local caminho: { Vector3 } = {}
	local t0 = os.clock()
	local raioDeLuz: Part? = nil
	local tipoAntigo = cam.CameraType
	cam.CameraType = Enum.CameraType.Scriptable
	local con
	con = RunService.RenderStepped:Connect(function()
		local t = os.clock() - t0
		-- câmera girando devagar e subindo
		local ang = t * 0.45
		local alvo = centro + Vector3.new(0, 6 + t * 1.6, 10)
		cam.CFrame = CFrame.lookAt(alvo + Vector3.new(math.sin(ang) * 34, 4 + t * 1.2, math.cos(ang) * 34), alvo)
		-- serpente
		if t < 4.2 then
			local s = math.min(t / 3.2, 1)
			local cab = buraco.Position
				+ Vector3.new(math.sin(t * 3) * 7 * s, -6 + s * 30 + math.sin(t * 5) * 1.5, math.cos(t * 3) * 7 * s)
			table.insert(caminho, 1, cab)
			if #caminho > N * 3 then
				table.remove(caminho)
			end
			for i, g in gomos do
				local pos = caminho[math.min(i * 3 - 2, #caminho)]
				g.CFrame = CFrame.new(pos)
			end
			fa.Rate = if t < 3 then 120 else 0
			anel.Size = Vector3.new(0.3, 2 + t * 10, 2 + t * 10)
			anel.Transparency = math.min(0.2 + t / 4, 1)
		end
		-- raio de luz e clarão quando a serpente termina de subir
		if t >= 3.3 and not raioDeLuz then
			local rl = Instance.new("Part")
			rl.Shape = Enum.PartType.Cylinder
			rl.Material = Enum.Material.Neon
			rl.Color = Color3.new(1, 1, 1):Lerp(cor, 0.3)
			rl.Anchored, rl.CanCollide, rl.CanQuery, rl.CastShadow = true, false, false, false
			rl.Size = Vector3.new(220, 1, 1)
			rl.CFrame = CFrame.new(buraco.Position + Vector3.new(0, 110, 0)) * CFrame.Angles(0, 0, math.rad(90))
			rl.Parent = pasta
			TweenService:Create(
				rl,
				TweenInfo.new(0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
				{ Size = Vector3.new(220, 14, 14) }
			):Play()
			raioDeLuz = rl
			for _, g in gomos do
				TweenService:Create(g, TweenInfo.new(0.5), { Size = Vector3.zero, Transparency = 1 }):Play()
			end
			clarao(Color3.new(1, 1, 1), 0.9)
			cartaoGrande(p, 2.6)
		end
		if t > 6.4 then
			con:Disconnect()
			cam.CameraType = if tipoAntigo == Enum.CameraType.Scriptable then Enum.CameraType.Custom else tipoAntigo
			TweenService:Create(
				cc,
				TweenInfo.new(0.6),
				{ TintColor = Color3.new(1, 1, 1), Contrast = 0, Brightness = 0, Saturation = 0 }
			):Play()
			for _, f in faixas do
				TweenService:Create(f, TweenInfo.new(0.5), { Size = UDim2.fromScale(1, 0) }):Play()
			end
			if raioDeLuz then
				TweenService
					:Create(raioDeLuz, TweenInfo.new(0.5), { Size = Vector3.new(220, 0.2, 0.2), Transparency = 1 })
					:Play()
			end
			task.delay(0.7, function()
				cc:Destroy()
				pasta:Destroy()
				for _, f in faixas do
					f:Destroy()
				end
			end)
		end
	end)
end

local function revelar(p: any, cartaoFita: Frame)
	local esc = Instance.new("UIScale")
	esc.Parent = cartaoFita
	TweenService:Create(esc, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1.12 })
		:Play()
	if p.rar == "Lendário" or p.rar == "Mítico" then
		task.wait(0.5)
		painel.Visible = false
		cinema(p)
		task.wait(7)
	elseif p.rar == "Raro" or p.rar == "Épico" then
		clarao(RAR[p.rar].cor, 0.6)
		cartaoGrande(p, 1.6)
		task.wait(2.2)
	else
		cartaoGrande(p, 1.1)
		task.wait(1.5)
	end
end

local function rodar()
	if girando then
		return
	end
	girando = true
	atualizar()
	local res = Giro:InvokeServer("girar")
	if not res then
		girando = false
		atualizar()
		if estado and estado.produto ~= 0 then
			MPS:PromptProductPurchase(plr, estado.produto)
		end
		return
	end
	for _, c in fita:GetChildren() do
		c:Destroy()
	end
	local ALVO, TOTAL = 34, 40
	local cartoes = {}
	for i = 1, TOTAL do
		local p = if i == ALVO then res.lista[res.premio] else sortearVisual(res.lista)
		cartoes[i] = cartao(p, i)
	end
	fita.Size = UDim2.fromOffset(TOTAL * (LARG + ESP), 130)
	fita.Position = UDim2.fromOffset(janela.AbsoluteSize.X / 2 - LARG / 2, 0)
	local desvio = math.random(-36, 36)
	local fim = janela.AbsoluteSize.X / 2 - ((ALVO - 1) * (LARG + ESP) + LARG / 2) + desvio
	local tw = TweenService:Create(
		fita,
		TweenInfo.new(5.2, Enum.EasingStyle.Quint, Enum.EasingDirection.Out),
		{ Position = UDim2.fromOffset(fim, 0) }
	)
	-- a agulha pula a cada cartão que passa
	local ultimoIdx = -1
	local con = RunService.RenderStepped:Connect(function()
		local idx = math.floor((janela.AbsoluteSize.X / 2 - fita.Position.X.Offset) / (LARG + ESP))
		if idx ~= ultimoIdx then
			ultimoIdx = idx
			agulha.Size = UDim2.new(0, 8, 1, 0)
			TweenService:Create(agulha, TweenInfo.new(0.08), { Size = UDim2.new(0, 4, 1, 0) }):Play()
		end
	end)
	tw:Play()
	tw.Completed:Wait()
	con:Disconnect()
	revelar(res.lista[res.premio], cartoes[ALVO])
	receber(res.estado)
	girando = false
	atualizar()
	if not painel.Visible then
		painel.Visible = true
	end
end

abrir.Activated:Connect(function()
	painel.Visible = not painel.Visible
end)
fechar.Activated:Connect(function()
	if not girando then
		painel.Visible = false
	end
end)
girar.Activated:Connect(rodar)
comprar.Activated:Connect(function()
	if estado and estado.produto ~= 0 then
		MPS:PromptProductPurchase(plr, estado.produto)
	end
end)

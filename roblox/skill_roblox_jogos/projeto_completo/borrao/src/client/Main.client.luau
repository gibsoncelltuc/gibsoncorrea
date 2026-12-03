-- Estúdio Borrão: tudo o que o jogador vê e sente.
-- Filme antigo (preto e branco, granulado, riscos, tremulação, vinheta), HUD de chaves com letra serifada,
-- lanterna (F), correr (Shift) com fôlego, coração batendo quando o Borrão chega perto,
-- "VOCÊ TEM CINCO SEGUNDOS PARA SE ESCONDER" com contagem, visão pelas frestas do armário e o susto (jumpscare).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local UIS = game:GetService("UserInputService")
local Lighting = game:GetService("Lighting")

local plr = Players.LocalPlayer
local cam = workspace.CurrentCamera
local Estado = RS:WaitForChild("EstadoBorrao")
local Susto = RS:WaitForChild("Susto")
local LanternaEv = RS:WaitForChild("Lanterna")
local SairArmario = RS:WaitForChild("SairArmario")
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"
local function tr(pt: string, en: string): string
	return if PT then pt else en
end

local SERIFA = Enum.Font.Antique
local CONDENSADA = Enum.Font.Oswald

-- ===== filme antigo =====
local cc = Instance.new("ColorCorrectionEffect")
cc.Name = "FilmeAntigo"
cc.Saturation = -1
cc.Contrast = 0.32
cc.Brightness = 0.02
cc.Parent = Lighting
local desfoque = Instance.new("BlurEffect")
desfoque.Size = 0
desfoque.Parent = Lighting

local gui = Instance.new("ScreenGui")
gui.Name = "Borrao"
gui.IgnoreGuiInset = true
gui.ResetOnSpawn = false
gui.DisplayOrder = 5
gui.Parent = plr:WaitForChild("PlayerGui")

local function frame(pai: Instance, cor: Color3, z: number?): Frame
	local f = Instance.new("Frame")
	f.BackgroundColor3 = cor
	f.BorderSizePixel = 0
	f.ZIndex = z or 1
	f.Parent = pai
	return f
end
local function rotulo(pai: Instance, txt: string, fonte: Enum.Font, z: number?): TextLabel
	local l = Instance.new("TextLabel")
	l.BackgroundTransparency = 1
	l.Text = txt
	l.Font = fonte
	l.TextColor3 = Color3.new(1, 1, 1)
	l.TextStrokeTransparency = 0.4
	l.TextScaled = true
	l.ZIndex = z or 10
	l.Parent = pai
	return l
end

-- vinheta: 4 faixas com degradê do preto para o transparente (força muda com o medo)
local vinheta = {}
for k, d in { { 0, 0, 1, 0.32, 90 }, { 0, 0.68, 1, 0.32, -90 }, { 0, 0, 0.32, 1, 0 }, { 0.68, 0, 0.32, 1, 180 } } do
	local f = frame(gui, Color3.new(0, 0, 0), 2)
	f.Position = UDim2.fromScale(d[1], d[2])
	f.Size = UDim2.fromScale(d[3], d[4])
	local g = Instance.new("UIGradient")
	g.Rotation = d[5]
	g.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.05),
		NumberSequenceKeypoint.new(0.55, 0.75),
		NumberSequenceKeypoint.new(1, 1),
	})
	g.Parent = f
	vinheta[k] = g
end
local function forcaVinheta(x: number) -- 0 normal, 1 pânico
	for _, g in vinheta do
		g.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.05 - x * 0.05),
			NumberSequenceKeypoint.new(0.55 + x * 0.3, 0.75 - x * 0.45),
			NumberSequenceKeypoint.new(1, 1),
		})
	end
end

-- granulado, poeira e riscos de película
local graos: { Frame } = {}
for i = 1, 70 do
	local g = frame(gui, if i % 2 == 0 then Color3.new(1, 1, 1) else Color3.new(0, 0, 0), 3)
	g.Size = UDim2.fromOffset(2, 2)
	g.BackgroundTransparency = 0.55
	graos[i] = g
end
local riscos: { Frame } = {}
for i = 1, 2 do
	local r = frame(gui, Color3.new(1, 1, 1), 3)
	r.Size = UDim2.new(0, 1, 1, 0)
	r.BackgroundTransparency = 1
	riscos[i] = r
end
local poeira = frame(gui, Color3.new(0, 0, 0), 3)
poeira.Size = UDim2.fromOffset(9, 6)
poeira.BackgroundTransparency = 1
Instance.new("UICorner", poeira).CornerRadius = UDim.new(1, 0)

local medo = 0 -- 0..1, sobe com o Borrão por perto
local acumulado = 0
RunService.RenderStepped:Connect(function(dt)
	acumulado += dt
	if acumulado < 1 / 24 then -- 24 quadros por segundo, como filme
		return
	end
	acumulado = 0
	for _, g in graos do
		g.Position = UDim2.fromScale(math.random(), math.random())
	end
	for _, r in riscos do
		if math.random() < 0.12 then
			r.Position = UDim2.fromScale(math.random(), 0)
			r.BackgroundTransparency = 0.35 + math.random() * 0.4
		else
			r.BackgroundTransparency = 1
		end
	end
	if math.random() < 0.05 then
		poeira.Position = UDim2.fromScale(math.random(), math.random())
		poeira.BackgroundTransparency = 0.2
	else
		poeira.BackgroundTransparency = 1
	end
	-- tremulação de projetor
	cc.Brightness = 0.02 + (math.random() - 0.5) * 0.05 - medo * 0.05
	cc.Contrast = 0.32 + medo * 0.2
end)

-- ===== HUD =====
local hudChaves = rotulo(gui, tr("chaves 0/3", "keys 0/3"), SERIFA)
hudChaves.AnchorPoint = Vector2.new(0.5, 0)
hudChaves.Position = UDim2.new(0.5, 0, 0, 44)
hudChaves.Size = UDim2.new(0.4, 0, 0, 22)
local hudCarrega = rotulo(gui, "", SERIFA)
hudCarrega.AnchorPoint = Vector2.new(0.5, 0)
hudCarrega.Position = UDim2.new(0.5, 0, 0, 68)
hudCarrega.Size = UDim2.new(0.4, 0, 0, 16)
hudCarrega.TextTransparency = 0.2
local hudTempo = rotulo(gui, "", SERIFA)
hudTempo.AnchorPoint = Vector2.new(1, 0)
hudTempo.Position = UDim2.new(1, -14, 0, 44)
hudTempo.Size = UDim2.new(0, 90, 0, 20)

local centro = rotulo(gui, "", CONDENSADA, 20)
centro.AnchorPoint = Vector2.new(0.5, 0.5)
centro.Position = UDim2.fromScale(0.5, 0.62)
centro.Size = UDim2.fromScale(0.7, 0.06)
centro.TextTransparency = 1
centro.TextStrokeTransparency = 1
local legenda = rotulo(gui, "", SERIFA, 20)
legenda.AnchorPoint = Vector2.new(0.5, 1)
legenda.Position = UDim2.new(0.5, 0, 1, -120)
legenda.Size = UDim2.fromScale(0.8, 0.035)
legenda.TextTransparency = 1
legenda.TextStrokeTransparency = 1
local numero = rotulo(gui, "", SERIFA, 20)
numero.AnchorPoint = Vector2.new(0.5, 0)
numero.Position = UDim2.fromScale(0.5, 0.1)
numero.Size = UDim2.fromScale(0.2, 0.1)
numero.TextTransparency = 1
local escalaNum = Instance.new("UIScale")
escalaNum.Parent = numero

local function mostrar(l: TextLabel, txt: string, dur: number)
	l.Text = txt
	TweenService:Create(l, TweenInfo.new(0.4), { TextTransparency = 0, TextStrokeTransparency = 0.4 }):Play()
	task.delay(dur, function()
		if l.Text == txt then
			TweenService:Create(l, TweenInfo.new(0.8), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
		end
	end)
end

-- botões (celular) e teclado
local function botao(txt: string, pos: UDim2): TextButton
	local b = Instance.new("TextButton")
	b.Size = UDim2.fromOffset(96, 56)
	b.Position = pos
	b.AnchorPoint = Vector2.new(1, 1)
	b.BackgroundColor3 = Color3.fromRGB(20, 20, 20)
	b.BackgroundTransparency = 0.25
	b.TextColor3 = Color3.new(1, 1, 1)
	b.Font = SERIFA
	b.TextScaled = true
	b.Text = txt
	b.ZIndex = 15
	Instance.new("UICorner", b).CornerRadius = UDim.new(0, 10)
	local s = Instance.new("UIStroke")
	s.Color = Color3.new(1, 1, 1)
	s.Thickness = 1.5
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	s.Parent = b
	b.Parent = gui
	return b
end
local bLanterna = botao(tr("LANTERNA", "LIGHT"), UDim2.new(1, -14, 1, -190))
local bCorrer = botao(tr("CORRER", "RUN"), UDim2.new(1, -118, 1, -190))
local bSair = botao(tr("SAIR (E)", "LEAVE (E)"), UDim2.new(0.5, 48, 1, -40))
bSair.Visible = false

-- bateria e fôlego
local barra = frame(gui, Color3.fromRGB(30, 30, 30), 14)
barra.AnchorPoint = Vector2.new(1, 1)
barra.Position = UDim2.new(1, -14, 1, -254)
barra.Size = UDim2.fromOffset(200, 8)
local barraLuz = frame(barra, Color3.new(1, 1, 1), 15)
barraLuz.Size = UDim2.fromScale(1, 1)
local barraFolego = frame(gui, Color3.fromRGB(30, 30, 30), 14)
barraFolego.AnchorPoint = Vector2.new(1, 1)
barraFolego.Position = UDim2.new(1, -14, 1, -268)
barraFolego.Size = UDim2.fromOffset(200, 5)
local folegoFill = frame(barraFolego, Color3.fromRGB(170, 170, 170), 15)
folegoFill.Size = UDim2.fromScale(1, 1)

local lanternaLigada = false
local function alternarLanterna()
	lanternaLigada = not lanternaLigada
	LanternaEv:FireServer(lanternaLigada)
end
bLanterna.Activated:Connect(alternarLanterna)

local correndo = false
local folego = 1
local function setCorrer(v: boolean)
	correndo = v
end
bCorrer.MouseButton1Down:Connect(function()
	setCorrer(true)
end)
bCorrer.MouseButton1Up:Connect(function()
	setCorrer(false)
end)
bSair.Activated:Connect(function()
	SairArmario:FireServer()
end)
UIS.InputBegan:Connect(function(i, gp)
	if gp then
		return
	end
	if i.KeyCode == Enum.KeyCode.F then
		alternarLanterna()
	elseif i.KeyCode == Enum.KeyCode.LeftShift then
		setCorrer(true)
	elseif i.KeyCode == Enum.KeyCode.E and bSair.Visible then
		SairArmario:FireServer()
	end
end)
UIS.InputEnded:Connect(function(i)
	if i.KeyCode == Enum.KeyCode.LeftShift then
		setCorrer(false)
	end
end)

-- ===== armário: visão pelas frestas =====
local frestas = Instance.new("Frame")
frestas.BackgroundTransparency = 1
frestas.Size = UDim2.fromScale(1, 1)
frestas.Visible = false
frestas.ZIndex = 12
frestas.Parent = gui
do
	-- preto em cima e embaixo, 3 frestas finas no meio separadas por tiras pretas
	local y = 0
	local faixas = {
		{ 0.4, true },
		{ 0.04, false },
		{ 0.035, true },
		{ 0.04, false },
		{ 0.035, true },
		{ 0.04, false },
		{ 0.41, true },
	}
	for _, f in faixas do
		if f[2] then
			local p = frame(frestas, Color3.fromRGB(6, 6, 6), 12)
			p.Position = UDim2.fromScale(0, y)
			p.Size = UDim2.fromScale(1, f[1] + 0.002)
		end
		y += f[1]
	end
end

-- ===== susto (jumpscare) =====
local susto = false
local function borroes(n: number, dur: number)
	for _ = 1, n do
		local b = frame(gui, Color3.new(0, 0, 0), 30)
		local s = math.random(120, 380)
		b.AnchorPoint = Vector2.new(0.5, 0.5)
		b.Position = UDim2.fromScale(math.random(), math.random())
		b.Size = UDim2.fromOffset(s, s * (0.6 + math.random() * 0.6))
		b.Rotation = math.random(0, 180)
		Instance.new("UICorner", b).CornerRadius = UDim.new(0.5, 0)
		local esc = Instance.new("UIScale")
		esc.Scale = 0.1
		esc.Parent = b
		TweenService:Create(esc, TweenInfo.new(0.12, Enum.EasingStyle.Back), { Scale = 1 }):Play()
		task.delay(dur, function()
			TweenService:Create(b, TweenInfo.new(0.6), { BackgroundTransparency = 1 }):Play()
			task.delay(0.65, function()
				b:Destroy()
			end)
		end)
	end
end

Susto.OnClientEvent:Connect(function(cabCF: CFrame)
	if susto then
		return
	end
	susto = true
	local tipo = cam.CameraType
	cam.CameraType = Enum.CameraType.Scriptable
	local fov0 = cam.FieldOfView
	-- rosto do Borrão colado na tela, zoom rápido e tremor forte
	local frente = cabCF * CFrame.new(0, -0.3, -7)
	local olhar = cabCF.Position
	cam.CFrame = CFrame.lookAt(frente.Position, olhar)
	cam.FieldOfView = 70
	TweenService:Create(cam, TweenInfo.new(0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { FieldOfView = 34 })
		:Play()
	local flash = frame(gui, Color3.new(1, 1, 1), 29)
	flash.Size = UDim2.fromScale(1, 1)
	TweenService:Create(flash, TweenInfo.new(0.25), { BackgroundTransparency = 1 }):Play()
	cc.Contrast = 0.9
	local t0 = os.clock()
	local con
	con = RunService.RenderStepped:Connect(function()
		local t = os.clock() - t0
		local f = math.max(0, 1 - t / 1.4)
		cam.CFrame = CFrame.lookAt(frente.Position, olhar)
			* CFrame.new((math.random() - 0.5) * f * 1.2, (math.random() - 0.5) * f * 1.2, 0)
			* CFrame.Angles(0, 0, (math.random() - 0.5) * f * 0.15)
		if t > 1.6 then
			con:Disconnect()
		end
	end)
	task.delay(0.55, function()
		borroes(9, 1.2)
	end)
	task.delay(1.6, function()
		local preto = frame(gui, Color3.new(0, 0, 0), 31)
		preto.Size = UDim2.fromScale(1, 1)
		task.delay(0.7, function()
			cam.FieldOfView = fov0
			cam.CameraType = if tipo == Enum.CameraType.Scriptable then Enum.CameraType.Custom else tipo
			TweenService:Create(preto, TweenInfo.new(1.2), { BackgroundTransparency = 1 }):Play()
			task.delay(1.3, function()
				preto:Destroy()
				flash:Destroy()
				susto = false
			end)
		end)
	end)
end)

-- ===== mensagens do servidor =====
local carregando = false
Estado.OnClientEvent:Connect(function(e: any)
	if e.tipo == "intervalo" then
		hudTempo.Text = ""
		legenda.Text = tr("próxima rodada em ", "next round in ") .. e.t
		legenda.TextTransparency = 0
		legenda.TextStrokeTransparency = 0.4
		if e.t <= 1 then
			task.delay(1, function()
				legenda.TextTransparency = 1
				legenda.TextStrokeTransparency = 1
			end)
		end
	elseif e.tipo == "inicio" then
		hudChaves.Text = tr("chaves 0/", "keys 0/") .. e.total
		hudCarrega.Text = ""
		mostrar(legenda, tr("ache as chaves. não faça barulho.", "find the keys. stay quiet."), 4)
	elseif e.tipo == "texto" then
		carregando = true
		hudCarrega.Text = tr("você carrega 1 chave", "you carry 1 key")
	elseif e.tipo == "chaves" then
		carregando = false
		hudCarrega.Text = ""
		hudChaves.Text = tr("chaves ", "keys ") .. e.n .. "/" .. e.total
	elseif e.tipo == "grande" then
		mostrar(centro, e.texto, 2.5)
	elseif e.tipo == "aviso" then
		mostrar(legenda, e.texto, 3)
	elseif e.tipo == "tempo" then
		hudTempo.Text = string.format("%d:%02d", e.resta // 60, e.resta % 60)
	elseif e.tipo == "cacada" then
		mostrar(legenda, tr("VOCÊ TEM CINCO SEGUNDOS PARA SE ESCONDER.", "YOU HAVE FIVE SECONDS TO HIDE."), 5)
		task.spawn(function()
			for n = e.seg, 1, -1 do
				numero.Text = tostring(n)
				numero.TextTransparency = 0
				escalaNum.Scale = 1.6
				TweenService:Create(escalaNum, TweenInfo.new(0.5, Enum.EasingStyle.Back), { Scale = 1 }):Play()
				TweenService:Create(numero, TweenInfo.new(0.9), { TextTransparency = 0.6 }):Play()
				task.wait(1)
			end
			numero.TextTransparency = 1
		end)
	elseif e.tipo == "fimcacada" then
		mostrar(legenda, tr("as luzes voltaram...", "the lights are back..."), 2.5)
	elseif e.tipo == "pego" then
		carregando = false
		hudCarrega.Text = ""
		mostrar(centro, tr("VOCÊ VIROU TINTA.", "YOU BECAME INK."), 3)
	elseif e.tipo == "fugiu" then
		carregando = false
		local f = frame(gui, Color3.new(1, 1, 1), 29)
		f.Size = UDim2.fromScale(1, 1)
		TweenService:Create(f, TweenInfo.new(1.5), { BackgroundTransparency = 1 }):Play()
		task.delay(1.6, function()
			f:Destroy()
		end)
		mostrar(centro, tr("VOCÊ ESCAPOU.", "YOU ESCAPED."), 3)
	elseif e.tipo == "fim" then
		hudTempo.Text = ""
		hudChaves.Text = tr("chaves 0/3", "keys 0/3")
		mostrar(legenda, tr("fim da rodada. escaparam: ", "round over. escaped: ") .. e.fugiram, 4)
	end
end)

-- ===== quadro a quadro: medo, coração, câmera no armário, correr =====
local batida = 0
local cameraDoArmario = false
RunService.RenderStepped:Connect(function(dt)
	local ch = plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	if not raiz or not hum then
		return
	end
	-- medo pela distância do Borrão
	local m = workspace:FindFirstChild("Borrao")
	local alvo = 0
	if m and m:IsA("Model") and m.PrimaryPart then
		local d = (m.PrimaryPart.Position - raiz.Position).Magnitude
		alvo = math.clamp(1 - (d - 12) / 45, 0, 1)
	end
	medo += (alvo - medo) * math.min(1, dt * 3)
	-- coração: pulso na vinheta, mais rápido com mais medo
	batida += dt * (1.1 + medo * 2.4)
	local pulso = math.max(0, math.sin(batida * math.pi * 2)) ^ 6
	forcaVinheta(math.clamp(medo * 0.7 + pulso * medo * 0.5, 0, 1))
	desfoque.Size = medo * 3 + pulso * medo * 4
	if not susto and medo > 0.4 then
		hum.CameraOffset = Vector3.new((math.random() - 0.5) * medo * 0.25, (math.random() - 0.5) * medo * 0.25, 0)
	else
		hum.CameraOffset = Vector3.zero
	end

	-- armário
	local escondido = ch:GetAttribute("Escondido") == true
	frestas.Visible = escondido and not susto
	bSair.Visible = escondido and not susto
	if escondido and not susto then
		cameraDoArmario = true
		cam.CameraType = Enum.CameraType.Scriptable
		local cabeca = raiz.CFrame * CFrame.new(0, 2.2, 0)
		local resp = math.sin(os.clock() * 1.6) * 0.04
		cam.CFrame = cabeca * CFrame.new(0, resp, 0)
		lanternaLigada = false
	elseif cameraDoArmario and not susto then
		-- só devolve a câmera se fomos nós que pegamos (a roleta também usa câmera de cinema)
		cameraDoArmario = false
		cam.CameraType = Enum.CameraType.Custom
	end

	-- correr com fôlego
	if correndo and folego > 0 and hum.MoveDirection.Magnitude > 0 then
		hum.WalkSpeed = 22
		folego = math.max(0, folego - dt / 4)
	else
		hum.WalkSpeed = if carregando then 14 else 16
		if not correndo then
			folego = math.min(1, folego + dt / 7)
		end
	end
	folegoFill.Size = UDim2.fromScale(folego, 1)
	barraLuz.Size = UDim2.fromScale((ch:GetAttribute("Bateria") or 100) / 100, 1)
end)

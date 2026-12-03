-- Estúdio Borrão: gera o estúdio de animação abandonado (corredores e salas em grade, tudo em tons de cinza).
-- Labirinto com laços (não é corredor único), portas com batente, rodapé e lambri, lâmpadas de teto que piscam,
-- armários para se esconder, mesas, quadros e rolos de filme. Uso: local m = Mapa.gerar()
local Mapa = {}

local C = 36 -- tamanho de cada sala (studs)
local H = 16 -- pé-direito
local PA = 13 -- altura da porta (o Borrão é alto)
local W, D = 6, 6 -- salas em X e em Z
local PORTA = 8

local CINZA_PAREDE = Color3.fromRGB(150, 148, 142)
local CINZA_LAMBRI = Color3.fromRGB(70, 68, 64)
local CHAO = Color3.fromRGB(88, 80, 72)
local TETO = Color3.fromRGB(60, 60, 60)

local pasta: Folder

local function bloco(tam: Vector3, cf: CFrame, cor: Color3, mat: Enum.Material?, pai: Instance?): Part
	local p = Instance.new("Part")
	p.Anchored = true
	p.Size = tam
	p.CFrame = cf
	p.Color = cor
	p.Material = mat or Enum.Material.SmoothPlastic
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = pai or pasta
	return p
end

-- parede reta com lambri (faixa escura embaixo) e rodapé; eixo "x" ou "z" diz para onde ela corre
local function parede(centro: Vector3, comprimento: number, eixo: string, altura: number?)
	local h = altura or H
	local tam = if eixo == "x" then Vector3.new(comprimento, h, 1) else Vector3.new(1, h, comprimento)
	local cf = CFrame.new(centro + Vector3.new(0, h / 2, 0))
	bloco(tam, cf, CINZA_PAREDE, Enum.Material.Plaster)
	local lam = if eixo == "x" then Vector3.new(comprimento, 4.5, 1.3) else Vector3.new(1.3, 4.5, comprimento)
	bloco(lam, CFrame.new(centro + Vector3.new(0, 2.25, 0)), CINZA_LAMBRI, Enum.Material.Wood)
	local fri = if eixo == "x" then Vector3.new(comprimento, 0.3, 1.5) else Vector3.new(1.5, 0.3, comprimento)
	bloco(fri, CFrame.new(centro + Vector3.new(0, 4.6, 0)), Color3.fromRGB(40, 40, 40), Enum.Material.Wood)
end

-- parede com vão de porta no meio e batente
local function paredeComPorta(centro: Vector3, eixo: string)
	local lado = (C - PORTA) / 2
	local dir = if eixo == "x" then Vector3.xAxis else Vector3.zAxis
	parede(centro - dir * (PORTA / 2 + lado / 2), lado, eixo)
	parede(centro + dir * (PORTA / 2 + lado / 2), lado, eixo)
	local verga = if eixo == "x" then Vector3.new(PORTA, H - PA, 1) else Vector3.new(1, H - PA, PORTA)
	bloco(verga, CFrame.new(centro + Vector3.new(0, PA + (H - PA) / 2, 0)), CINZA_PAREDE, Enum.Material.Plaster)
	for _, s in { -1, 1 } do
		local tb = if eixo == "x" then Vector3.new(0.6, PA, 1.6) else Vector3.new(1.6, PA, 0.6)
		bloco(
			tb,
			CFrame.new(centro + dir * s * (PORTA / 2) + Vector3.new(0, PA / 2, 0)),
			CINZA_LAMBRI,
			Enum.Material.Wood
		)
	end
end

local function centroCelula(i: number, j: number): Vector3
	return Vector3.new(i * C, 0, j * C)
end

local function armario(pos: Vector3, olhaPara: Vector3): Model
	local m = Instance.new("Model")
	m.Name = "Armario"
	local cf = CFrame.lookAt(pos + Vector3.new(0, 4.5, 0), Vector3.new(olhaPara.X, pos.Y + 4.5, olhaPara.Z))
	local corpo = bloco(Vector3.new(4.4, 9, 3.4), cf, Color3.fromRGB(95, 95, 98), Enum.Material.DiamondPlate, m)
	corpo.Name = "Corpo"
	local porta = bloco(
		Vector3.new(4, 8.4, 0.3),
		cf * CFrame.new(0, 0, -1.75),
		Color3.fromRGB(120, 120, 124),
		Enum.Material.Metal,
		m
	)
	porta.Name = "Porta"
	for k = 0, 2 do -- frestas por onde se espia
		bloco(Vector3.new(2.6, 0.18, 0.1), cf * CFrame.new(0, 2.6 - k * 0.5, -1.95), Color3.new(0, 0, 0), nil, m)
	end
	local pp = Instance.new("ProximityPrompt")
	pp.ActionText = "Esconder"
	pp.ObjectText = "Armário"
	pp.HoldDuration = 0.25
	pp.MaxActivationDistance = 8
	pp.RequiresLineOfSight = false
	pp.Parent = porta
	m:SetAttribute("Dentro", cf * CFrame.new(0, -1.2, 0.2)) -- de frente para a porta
	m.PrimaryPart = corpo
	m.Parent = pasta
	return m
end

local function mesa(pos: Vector3, giro: number)
	local cf = CFrame.new(pos) * CFrame.Angles(0, giro, 0)
	bloco(Vector3.new(7, 0.5, 3.6), cf * CFrame.new(0, 3, 0), Color3.fromRGB(78, 66, 56), Enum.Material.Wood)
	for _, x in { -3, 3 } do
		for _, z in { -1.5, 1.5 } do
			bloco(Vector3.new(0.4, 3, 0.4), cf * CFrame.new(x, 1.5, z), Color3.fromRGB(50, 44, 40), Enum.Material.Wood)
		end
	end
	-- prancheta de animador e rolo de filme em cima
	bloco(
		Vector3.new(2.4, 0.1, 1.8),
		cf * CFrame.new(-1.6, 3.3, 0) * CFrame.Angles(0, 0.2, math.rad(12)),
		Color3.fromRGB(220, 218, 210)
	)
	local rolo = bloco(
		Vector3.new(0.4, 2, 2),
		cf * CFrame.new(2, 4.3, 0) * CFrame.Angles(0, 0, 0),
		Color3.fromRGB(35, 35, 35),
		Enum.Material.Metal
	)
	rolo.Shape = Enum.PartType.Cylinder
end

local function quadro(pos: Vector3, normal: Vector3)
	local cf = CFrame.lookAt(pos, pos + normal)
	bloco(Vector3.new(4.4, 3.4, 0.2), cf, Color3.fromRGB(30, 30, 30), Enum.Material.Wood)
	local tela = bloco(Vector3.new(3.8, 2.8, 0.1), cf * CFrame.new(0, 0, -0.12), Color3.fromRGB(205, 200, 190))
	-- rabisco do monstro (círculo preto e sorriso branco) no quadro
	local cab = bloco(
		Vector3.new(0.05, 1.5, 1.5),
		cf * CFrame.new(0, 0.1, -0.2) * CFrame.Angles(0, math.rad(90), 0),
		Color3.new(0, 0, 0),
		nil,
		tela.Parent
	)
	cab.Shape = Enum.PartType.Cylinder
	bloco(Vector3.new(0.9, 0.12, 0.06), cf * CFrame.new(0, -0.15, -0.25), Color3.new(1, 1, 1))
end

function Mapa.gerar(): any
	pasta = Instance.new("Folder")
	pasta.Name = "Estudio"
	pasta.Parent = workspace
	local rng = Random.new()

	-- piso e teto únicos
	local tamTotal = Vector3.new(W * C, 1, D * C)
	local meio = Vector3.new((W - 1) * C / 2, 0, (D - 1) * C / 2)
	bloco(tamTotal, CFrame.new(meio - Vector3.new(0, 0.5, 0)), CHAO, Enum.Material.WoodPlanks)
	bloco(tamTotal, CFrame.new(meio + Vector3.new(0, H + 0.5, 0)), TETO, Enum.Material.Plaster)

	-- labirinto: busca em profundidade + 35% de paredes extras abertas (para ter rotas de fuga)
	local abertoL: { [string]: boolean } = {} -- parede entre (i,j) e (i+1,j)
	local abertoS: { [string]: boolean } = {} -- parede entre (i,j) e (i,j+1)
	local visto: { [string]: boolean } = {}
	local pilha = { { 0, 0 } }
	visto["0,0"] = true
	while #pilha > 0 do
		local c = pilha[#pilha]
		local viz = {}
		for _, d in { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } } do
			local ni, nj = c[1] + d[1], c[2] + d[2]
			if ni >= 0 and nj >= 0 and ni < W and nj < D and not visto[ni .. "," .. nj] then
				table.insert(viz, { ni, nj, d })
			end
		end
		if #viz == 0 then
			table.remove(pilha)
		else
			local v = viz[rng:NextInteger(1, #viz)]
			local d = v[3]
			if d[1] ~= 0 then
				abertoL[math.min(c[1], v[1]) .. "," .. c[2]] = true
			else
				abertoS[c[1] .. "," .. math.min(c[2], v[2])] = true
			end
			visto[v[1] .. "," .. v[2]] = true
			table.insert(pilha, { v[1], v[2] })
		end
	end
	for i = 0, W - 1 do
		for j = 0, D - 1 do
			if rng:NextNumber() < 0.35 then
				abertoL[i .. "," .. j] = true
			end
			if rng:NextNumber() < 0.35 then
				abertoS[i .. "," .. j] = true
			end
		end
	end

	-- paredes internas
	for i = 0, W - 1 do
		for j = 0, D - 1 do
			local c = centroCelula(i, j)
			if i < W - 1 then
				local p = c + Vector3.new(C / 2, 0, 0)
				if abertoL[i .. "," .. j] then
					paredeComPorta(p, "z")
				else
					parede(p, C, "z")
				end
			end
			if j < D - 1 then
				local p = c + Vector3.new(0, 0, C / 2)
				if abertoS[i .. "," .. j] then
					paredeComPorta(p, "x")
				else
					parede(p, C, "x")
				end
			end
		end
	end
	-- paredes de borda (a saída fica na parede oeste da sala 0,0)
	local saidaPos = centroCelula(0, 0) - Vector3.new(C / 2, 0, 0)
	for j = 0, D - 1 do
		local p = centroCelula(0, j) - Vector3.new(C / 2, 0, 0)
		if j == 0 then
			paredeComPorta(p, "z")
		else
			parede(p, C, "z")
		end
		parede(centroCelula(W - 1, j) + Vector3.new(C / 2, 0, 0), C, "z")
	end
	for i = 0, W - 1 do
		parede(centroCelula(i, 0) - Vector3.new(0, 0, C / 2), C, "x")
		parede(centroCelula(i, D - 1) + Vector3.new(0, 0, C / 2), C, "x")
	end

	-- porta de saída trancada e painel das 3 chaves
	local portaSaida = bloco(
		Vector3.new(1.2, PA, PORTA),
		CFrame.new(saidaPos + Vector3.new(0, PA / 2, 0)),
		Color3.fromRGB(40, 36, 34),
		Enum.Material.Wood
	)
	portaSaida.Name = "PortaSaida"
	local sg = Instance.new("SurfaceGui")
	sg.Face = Enum.NormalId.Right
	sg.Parent = portaSaida
	local tl = Instance.new("TextLabel")
	tl.Size = UDim2.fromScale(1, 0.3)
	tl.BackgroundTransparency = 1
	tl.Text = "SAÍDA"
	tl.TextScaled = true
	tl.Font = Enum.Font.Antique
	tl.TextColor3 = Color3.new(1, 1, 1)
	tl.Parent = sg
	local painel = bloco(
		Vector3.new(0.6, 3, 4.6),
		CFrame.new(saidaPos + Vector3.new(1, 5, PORTA / 2 + 4)),
		Color3.fromRGB(55, 55, 55),
		Enum.Material.Metal
	)
	painel.Name = "PainelChaves"
	local slots = {}
	for k = 1, 3 do
		local s = bloco(
			Vector3.new(0.3, 0.8, 0.8),
			painel.CFrame * CFrame.new(0.4, 0, (k - 2) * 1.4),
			Color3.fromRGB(20, 20, 20),
			Enum.Material.Neon
		)
		s.Shape = Enum.PartType.Ball
		slots[k] = s
	end
	local pp = Instance.new("ProximityPrompt")
	pp.ActionText = "Entregar chave"
	pp.ObjectText = "Painel"
	pp.HoldDuration = 0.6
	pp.RequiresLineOfSight = false
	pp.Parent = painel
	local fuga = bloco(Vector3.new(6, 10, PORTA + 4), CFrame.new(saidaPos - Vector3.new(6, -5, 0)), Color3.new(1, 1, 1))
	fuga.Transparency = 1
	fuga.CanCollide = false
	fuga.Name = "ZonaFuga"
	-- corredor de fuga com luz forte do lado de fora (a "luz do dia" depois do pesadelo)
	bloco(Vector3.new(14, 1, PORTA + 4), CFrame.new(saidaPos - Vector3.new(7, 0.5, 0)), CHAO, Enum.Material.WoodPlanks)
	local sol = bloco(
		Vector3.new(1, 12, PORTA + 4),
		CFrame.new(saidaPos - Vector3.new(14, -6, 0)),
		Color3.new(1, 1, 1),
		Enum.Material.Neon
	)
	local ls = Instance.new("SurfaceLight")
	ls.Face = Enum.NormalId.Right
	ls.Range = 30
	ls.Brightness = 4
	ls.Parent = sol

	-- lâmpadas, armários e móveis por sala
	local lampadas: { PointLight } = {}
	local armarios: { Model } = {}
	local celulas: { Vector3 } = {}
	for i = 0, W - 1 do
		for j = 0, D - 1 do
			local c = centroCelula(i, j)
			table.insert(celulas, c)
			local fio = bloco(Vector3.new(0.1, 1, 0.1), CFrame.new(c + Vector3.new(0, H - 0.5, 0)), Color3.new(0, 0, 0))
			fio.CanCollide = false
			local cupula = bloco(
				Vector3.new(1.4, 2.4, 2.4),
				CFrame.new(c + Vector3.new(0, H - 1.4, 0)) * CFrame.Angles(0, 0, math.rad(90)),
				Color3.fromRGB(240, 236, 220),
				Enum.Material.Neon
			)
			cupula.Shape = Enum.PartType.Cylinder
			cupula.Name = "Lampada"
			cupula.CanCollide = false
			local luz = Instance.new("PointLight")
			luz.Range = 26
			luz.Brightness = 1.6
			luz.Color = Color3.fromRGB(255, 244, 220)
			luz.Shadows = true
			luz.Parent = cupula
			table.insert(lampadas, luz)
			if not (i == 0 and j == 0) then
				local q = rng:NextInteger(1, 4)
				local cantos =
					{ Vector3.new(-1, 0, -1), Vector3.new(1, 0, -1), Vector3.new(-1, 0, 1), Vector3.new(1, 0, 1) }
				if rng:NextNumber() < 0.55 then
					local k = cantos[q] * (C / 2 - 3)
					table.insert(armarios, armario(c + k, c))
				end
				if rng:NextNumber() < 0.6 then
					local k = cantos[(q % 4) + 1] * (C / 2 - 7)
					mesa(c + k, rng:NextNumber() * math.pi)
				end
				if rng:NextNumber() < 0.5 then
					quadro(c + Vector3.new(0, 7.5, -C / 2 + 0.7), Vector3.new(0, 0, 1))
				end
			end
		end
	end

	-- lobby (sala clara separada, onde se nasce e espera a próxima rodada)
	local lobby = Vector3.new(-90, 0, (D - 1) * C / 2)
	bloco(
		Vector3.new(50, 1, 50),
		CFrame.new(lobby - Vector3.new(0, 0.5, 0)),
		Color3.fromRGB(120, 116, 110),
		Enum.Material.WoodPlanks
	)
	for _, d in { Vector3.new(25, 0, 0), Vector3.new(-25, 0, 0) } do
		parede(lobby + d, 50, "z")
	end
	for _, d in { Vector3.new(0, 0, 25), Vector3.new(0, 0, -25) } do
		parede(lobby + d, 50, "x")
	end
	local sp = Instance.new("SpawnLocation")
	sp.Anchored = true
	sp.Size = Vector3.new(10, 1, 10)
	sp.CFrame = CFrame.new(lobby + Vector3.new(0, 0.1, 0))
	sp.Color = Color3.fromRGB(200, 200, 200)
	sp.Material = Enum.Material.SmoothPlastic
	sp.Duration = 0
	sp.Parent = pasta
	local lampLobby = bloco(
		Vector3.new(4, 0.6, 4),
		CFrame.new(lobby + Vector3.new(0, H - 0.5, 0)),
		Color3.new(1, 1, 1),
		Enum.Material.Neon
	)
	local ll = Instance.new("SurfaceLight")
	ll.Face = Enum.NormalId.Bottom
	ll.Range = 40
	ll.Brightness = 3
	ll.Parent = lampLobby
	bloco(Vector3.new(50, 1, 50), CFrame.new(lobby + Vector3.new(0, H + 0.5, 0)), TETO, Enum.Material.Plaster)

	return {
		celulas = celulas,
		inicio = centroCelula(0, 0),
		fim = centroCelula(W - 1, D - 1),
		lampadas = lampadas,
		armarios = armarios,
		portaSaida = portaSaida,
		painel = painel,
		slots = slots,
		fuga = fuga,
		lobby = lobby,
		C = C,
		H = H,
	}
end

return Mapa

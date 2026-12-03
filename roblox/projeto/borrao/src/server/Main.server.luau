-- Estúdio Borrão (jogo 10): terror em preto e branco num estúdio de desenho animado abandonado.
-- Inspirado no formato do reel do jogo "TINTA" (vixyblox_): personagem de desenho antigo que virou pesadelo.
-- Tudo aqui é original: o monstro (Borrão), o mapa, as regras e os textos.
-- Rodada: ache as 3 chaves (carrega 1 por vez), entregue no painel, a porta abre, fuja. O Borrão patrulha,
-- assobia, persegue quem ele vê (lanterna acesa chama atenção) e de tempos em tempos vem a CAÇADA:
-- "VOCÊ TEM 5 SEGUNDOS PARA SE ESCONDER" -> as luzes apagam e ele sabe onde está quem ficou fora do armário.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SSS = game:GetService("ServerScriptService")
local Lighting = game:GetService("Lighting")
local DSS = game:GetService("DataStoreService")
local PathfindingService = game:GetService("PathfindingService")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")

local pastaServer = script.Parent
local Mapa = require(pastaServer:WaitForChild("Mapa"))
local Monstro = require(pastaServer:WaitForChild("Monstro"))

-- sons: cole aqui IDs de áudio da Creator Store (Studio > Toolbox > Audio). 0 = sem som.
local SOM = {
	assobio = 0, -- assobio de desenho antigo, em loop (o jogador ouve ele chegando)
	passos = 0,
	cacada = 0, -- sirene/acorde grave no início da caçada
	susto = 0, -- grito do jumpscare
	porta = 0,
	chave = 0,
}

local TEMPO_RODADA = 420
local INTERVALO = 15
local NUM_CHAVES = 3

local function remoto(nome: string, classe: string?): any
	local r = Instance.new(classe or "RemoteEvent")
	r.Name = nome
	r.Parent = RS
	return r
end
local Estado = remoto("EstadoBorrao")
local Susto = remoto("Susto")
local LanternaEv = remoto("Lanterna")
local SairArmario = remoto("SairArmario")
local DarMoedas = Instance.new("BindableEvent")
DarMoedas.Name = "DarMoedas"
DarMoedas.Parent = SSS

local function som(id: number, pai: Instance, volume: number?, loop: boolean?): Sound?
	if id == 0 then
		return nil
	end
	local s = Instance.new("Sound")
	s.SoundId = "rbxassetid://" .. id
	s.Volume = volume or 0.8
	s.Looped = loop or false
	s.RollOffMaxDistance = 90
	s.Parent = pai
	s:Play()
	if not loop then
		Debris:AddItem(s, 8)
	end
	return s
end

-- luz do mundo: noite total, névoa cinza (o preto e branco é feito no cliente)
Lighting.ClockTime = 0
Lighting.Brightness = 0
Lighting.Ambient = Color3.fromRGB(18, 18, 18)
Lighting.OutdoorAmbient = Color3.fromRGB(12, 12, 12)
Lighting.GlobalShadows = true
Lighting.EnvironmentDiffuseScale = 0.2
Lighting.EnvironmentSpecularScale = 0.4
local atm = Lighting:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere")
atm.Density = 0.45
atm.Haze = 2
atm.Color = Color3.fromRGB(60, 60, 60)
atm.Decay = Color3.fromRGB(20, 20, 20)
atm.Glare = 0
atm.Parent = Lighting
local bloom = Lighting:FindFirstChildOfClass("BloomEffect") or Instance.new("BloomEffect")
bloom.Intensity = 1.2
bloom.Size = 30
bloom.Threshold = 0.9
bloom.Parent = Lighting

local mapa = Mapa.gerar()

-- dados salvos (padrão seguro: UpdateAsync com 3 tentativas; não salva se o carregamento falhou)
local okStore, Store = pcall(function()
	return DSS:GetDataStore("borrao_v1")
end)
local dados: { [Player]: any } = {}
local semSave: { [Player]: boolean } = {}

local function carregar(plr: Player)
	local d = { tinta = 0, fugas = 0 }
	if okStore then
		local ok, v = false, nil
		for _ = 1, 3 do
			ok, v = pcall(function()
				return Store:GetAsync("p_" .. plr.UserId)
			end)
			if ok then
				break
			end
			task.wait(1)
		end
		if not ok then
			semSave[plr] = true
		elseif type(v) == "table" then
			d.tinta = v.tinta or 0
			d.fugas = v.fugas or 0
		end
	end
	dados[plr] = d
	local ls = Instance.new("Folder")
	ls.Name = "leaderstats"
	local t = Instance.new("IntValue")
	t.Name = "Tinta"
	t.Value = d.tinta
	t.Parent = ls
	local f = Instance.new("IntValue")
	f.Name = "Fugas"
	f.Value = d.fugas
	f.Parent = ls
	ls.Parent = plr
end

local function salvar(plr: Player)
	local d = dados[plr]
	if not d or not okStore or semSave[plr] then
		return
	end
	for _ = 1, 3 do
		local ok = pcall(function()
			Store:UpdateAsync("p_" .. plr.UserId, function()
				return { tinta = d.tinta, fugas = d.fugas }
			end)
		end)
		if ok then
			return
		end
		task.wait(1)
	end
end

local function darTinta(plr: Player, n: number)
	local d = dados[plr]
	if not d then
		return
	end
	d.tinta += n
	local ls = plr:FindFirstChild("leaderstats")
	local v = ls and ls:FindFirstChild("Tinta") :: IntValue?
	if v then
		v.Value = d.tinta
	end
end
DarMoedas.Event:Connect(darTinta)

Players.PlayerAdded:Connect(function(plr)
	carregar(plr)
	plr.CharacterAdded:Connect(function(ch)
		-- lanterna no peito (todo mundo vê o facho; a do Borrão "vê" também)
		local raiz = ch:WaitForChild("HumanoidRootPart", 5)
		if raiz then
			local foco = Instance.new("SpotLight")
			foco.Name = "Lanterna"
			foco.Angle = 50
			foco.Range = 48
			foco.Brightness = 3.2
			foco.Color = Color3.fromRGB(255, 250, 235)
			foco.Shadows = true
			foco.Face = Enum.NormalId.Front
			foco.Enabled = false
			foco.Parent = raiz
		end
		ch:SetAttribute("Bateria", 100)
	end)
end)
Players.PlayerRemoving:Connect(function(plr)
	salvar(plr)
	dados[plr] = nil
	semSave[plr] = nil
end)
game:BindToClose(function()
	for _, p in Players:GetPlayers() do
		salvar(p)
	end
end)
task.spawn(function()
	while true do
		task.wait(90)
		for _, p in Players:GetPlayers() do
			salvar(p)
		end
	end
end)

-- lanterna: liga/desliga no servidor, gasta bateria ligada e recarrega devagar desligada
LanternaEv.OnServerEvent:Connect(function(plr, ligar: any)
	local ch = plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart")
	local foco = raiz and raiz:FindFirstChild("Lanterna") :: SpotLight?
	if not foco or ch:GetAttribute("Escondido") then
		return
	end
	foco.Enabled = ligar == true and (ch:GetAttribute("Bateria") or 0) > 3
end)
task.spawn(function()
	while true do
		task.wait(0.5)
		for _, p in Players:GetPlayers() do
			local ch = p.Character
			local raiz = ch and ch:FindFirstChild("HumanoidRootPart")
			local foco = raiz and raiz:FindFirstChild("Lanterna") :: SpotLight?
			if foco then
				local b = ch:GetAttribute("Bateria") or 100
				b = if foco.Enabled then b - 1.1 else math.min(100, b + 0.35)
				if b <= 0 then
					foco.Enabled = false
					b = 0
				end
				ch:SetAttribute("Bateria", b)
				-- pisca quando está acabando
				if foco.Enabled and b < 15 and math.random() < 0.3 then
					foco.Enabled = false
					task.delay(0.08, function()
						foco.Enabled = true
					end)
				end
			end
		end
	end
end)

-- ===== estado da rodada =====
local rodada = {
	ativa = false,
	participantes = {} :: { [Player]: string }, -- "vivo" | "pego" | "fugiu"
	entregues = 0,
	chaves = {} :: { Model },
	monstro = nil :: Model?,
	cacada = false,
	inicio = 0,
}

local function avisar(t: { [string]: any }, plr: Player?)
	if plr then
		Estado:FireClient(plr, t)
	else
		Estado:FireAllClients(t)
	end
end

local function lampadas(ligadas: boolean)
	for _, l in mapa.lampadas do
		l.Enabled = ligadas
		local c = l.Parent :: BasePart
		c.Material = if ligadas then Enum.Material.Neon else Enum.Material.SmoothPlastic
		c.Color = if ligadas then Color3.fromRGB(240, 236, 220) else Color3.fromRGB(50, 50, 50)
	end
end

-- lâmpadas piscando ao acaso (mais perto do Borrão, mais piscam)
task.spawn(function()
	while true do
		task.wait(0.15)
		if not rodada.cacada then
			local m = rodada.monstro
			local mpos = m and m.PrimaryPart and m.PrimaryPart.Position
			for _, l in mapa.lampadas do
				local c = l.Parent :: BasePart
				local perto = mpos and (c.Position - mpos).Magnitude < 40
				if math.random() < (if perto then 0.25 else 0.01) then
					l.Enabled = false
					c.Material = Enum.Material.SmoothPlastic
					task.delay(math.random() * 0.12 + 0.04, function()
						if not rodada.cacada then
							l.Enabled = true
							c.Material = Enum.Material.Neon
						end
					end)
				end
			end
		end
	end
end)

local function chaveModelo(pos: Vector3): Model
	local m = Instance.new("Model")
	m.Name = "Chave"
	local function p(tam: Vector3, cf: CFrame, forma: Enum.PartType?): Part
		local x = Instance.new("Part")
		x.Anchored = true
		x.CanCollide = false
		x.Size = tam
		x.CFrame = cf
		x.Shape = forma or Enum.PartType.Block
		x.Color = Color3.fromRGB(245, 240, 225)
		x.Material = Enum.Material.Neon
		x.Parent = m
		return x
	end
	local base = CFrame.new(pos + Vector3.new(0, 3.8, 0))
	local argola = p(Vector3.new(0.3, 1.3, 1.3), base * CFrame.new(0, 0.9, 0), Enum.PartType.Cylinder)
	p(Vector3.new(0.25, 1.8, 0.25), base * CFrame.new(0, -0.4, 0))
	p(Vector3.new(0.25, 0.25, 0.6), base * CFrame.new(0, -1.1, 0.3))
	p(Vector3.new(0.25, 0.25, 0.45), base * CFrame.new(0, -0.7, 0.25))
	local luz = Instance.new("PointLight")
	luz.Range = 9
	luz.Brightness = 1.2
	luz.Parent = argola
	local pp = Instance.new("ProximityPrompt")
	pp.ActionText = "Pegar chave"
	pp.ObjectText = "Chave"
	pp.HoldDuration = 0.4
	pp.RequiresLineOfSight = false
	pp.Parent = argola
	m.PrimaryPart = argola
	m.Parent = workspace
	-- gira e flutua
	task.spawn(function()
		local t = 0
		while m.Parent do
			t += task.wait()
			local cf = CFrame.new(pos + Vector3.new(0, 3.8 + math.sin(t * 2) * 0.25, 0)) * CFrame.Angles(0, t * 1.5, 0)
			m:PivotTo(cf)
		end
	end)
	pp.Triggered:Connect(function(plr)
		local ch = plr.Character
		if not rodada.ativa or rodada.participantes[plr] ~= "vivo" or not ch or ch:GetAttribute("Carregando") then
			return
		end
		ch:SetAttribute("Carregando", true)
		som(SOM.chave, argola)
		local i = table.find(rodada.chaves, m)
		if i then
			table.remove(rodada.chaves, i)
		end
		m:Destroy()
		avisar({ tipo = "texto", texto = "você carrega 1 chave" }, plr)
	end)
	table.insert(rodada.chaves, m)
	return m
end

local function poca(pos: Vector3, tam: number)
	local p = Instance.new("Part")
	p.Shape = Enum.PartType.Cylinder
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.Size = Vector3.new(0.08, tam, tam * (0.7 + math.random() * 0.6))
	p.CFrame = CFrame.new(pos.X, 0.05, pos.Z) * CFrame.Angles(0, math.random() * 6.28, math.rad(90))
	p.Color = Color3.fromRGB(5, 5, 5)
	p.Material = Enum.Material.Glass
	p.Reflectance = 0.15
	p.Parent = workspace
	Debris:AddItem(p, 25)
end

-- respingo de tinta na parede mais próxima (fica marcado onde alguém foi pego)
local function respingo(origem: Vector3)
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { workspace:FindFirstChild("Estudio") :: Instance }
	for _ = 1, 4 do
		local dir = Vector3.new(math.random() - 0.5, math.random() * 0.4, math.random() - 0.5).Unit * 30
		local r = workspace:Raycast(origem + Vector3.new(0, 4, 0), dir, params)
		if r then
			for k = 1, 6 do
				local g = Instance.new("Part")
				g.Shape = Enum.PartType.Cylinder
				g.Anchored = true
				g.CanCollide = false
				g.CanQuery = false
				local s = if k == 1 then 3.2 else math.random() * 1.2 + 0.3
				g.Size = Vector3.new(0.06, s, s)
				local off = if k == 1
					then Vector3.zero
					else Vector3.new(math.random() - 0.5, math.random() - 0.5, math.random() - 0.5) * 4
				g.CFrame = CFrame.lookAt(r.Position + r.Normal * 0.05 + off, r.Position + r.Normal * 2 + off)
					* CFrame.Angles(0, math.rad(90), 0)
				g.Color = Color3.fromRGB(5, 5, 5)
				g.Material = Enum.Material.SmoothPlastic
				g.Parent = workspace
				Debris:AddItem(g, 60)
			end
			return
		end
	end
end

local function vivos(): { Player }
	local l = {}
	for p, st in rodada.participantes do
		if st == "vivo" and p.Parent then
			table.insert(l, p)
		end
	end
	return l
end

local function irParaLobby(plr: Player)
	local ch = plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	if raiz then
		raiz.Anchored = false
		ch:SetAttribute("Escondido", nil)
		ch:SetAttribute("Carregando", nil)
		raiz.CFrame = CFrame.new(mapa.lobby + Vector3.new(math.random(-8, 8), 4, math.random(-8, 8)))
		local foco = raiz:FindFirstChild("Lanterna") :: SpotLight?
		if foco then
			foco.Enabled = false
		end
	end
end

-- jogador pego: susto no cliente, tinta na parede, a chave cai no chão, vira espectador
local function pegar(plr: Player)
	if rodada.participantes[plr] ~= "vivo" then
		return
	end
	rodada.participantes[plr] = "pego"
	local ch = plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	local m = rodada.monstro
	local cab = m and m:FindFirstChild("Cabeca") :: BasePart?
	if raiz then
		raiz.Anchored = true
		if ch:GetAttribute("Carregando") then
			chaveModelo(raiz.Position - Vector3.new(0, raiz.Position.Y, 0))
		end
		respingo(raiz.Position)
		poca(raiz.Position, 7)
	end
	if cab then
		Susto:FireClient(plr, cab.CFrame)
		som(SOM.susto, cab, 1.2)
	end
	avisar({ tipo = "aviso", texto = plr.DisplayName .. " foi pego pelo Borrão" })
	task.delay(2.2, function()
		irParaLobby(plr)
		avisar({ tipo = "pego" }, plr)
	end)
end

-- esconder/sair do armário
for _, a in mapa.armarios do
	local porta = a:FindFirstChild("Porta") :: BasePart
	local pp = porta:FindFirstChildOfClass("ProximityPrompt") :: ProximityPrompt
	pp.Triggered:Connect(function(plr)
		local ch = plr.Character
		local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
		if not raiz or rodada.participantes[plr] ~= "vivo" or a:GetAttribute("Ocupado") then
			return
		end
		a:SetAttribute("Ocupado", plr.UserId)
		ch:SetAttribute("Escondido", true)
		ch:SetAttribute("EntrouEm", os.clock())
		ch:SetAttribute("Armario", a:GetFullName())
		local foco = raiz:FindFirstChild("Lanterna") :: SpotLight?
		if foco then
			foco.Enabled = false
		end
		raiz.Anchored = true
		raiz.CFrame = a:GetAttribute("Dentro") :: CFrame
		pp.Enabled = false
		-- porta bate
		local cf0 = porta.CFrame
		TweenService:Create(porta, TweenInfo.new(0.12), { CFrame = cf0 * CFrame.new(0, 0, 0.1) }):Play()
		task.delay(0.12, function()
			porta.CFrame = cf0
		end)
	end)
end
local function sairDoArmario(plr: Player)
	local ch = plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not raiz or not ch:GetAttribute("Escondido") then
		return
	end
	for _, a in mapa.armarios do
		if a:GetAttribute("Ocupado") == plr.UserId then
			a:SetAttribute("Ocupado", nil)
			local pp = (a:FindFirstChild("Porta") :: BasePart):FindFirstChildOfClass(
					"ProximityPrompt"
				) :: ProximityPrompt
			pp.Enabled = true
			local frente = (a:GetAttribute("Dentro") :: CFrame) * CFrame.new(0, 1.2, -4.5)
			raiz.CFrame = frente
		end
	end
	ch:SetAttribute("Escondido", nil)
	raiz.Anchored = false
end
SairArmario.OnServerEvent:Connect(sairDoArmario)

-- painel: entrega uma chave por vez; com 3 a porta abre
local painelPP = mapa.painel:FindFirstChildOfClass("ProximityPrompt") :: ProximityPrompt
painelPP.Triggered:Connect(function(plr)
	local ch = plr.Character
	if not rodada.ativa or not ch or not ch:GetAttribute("Carregando") then
		return
	end
	ch:SetAttribute("Carregando", nil)
	rodada.entregues += 1
	darTinta(plr, 15)
	local slot = mapa.slots[rodada.entregues]
	if slot then
		slot.Color = Color3.fromRGB(250, 250, 245)
		local l = Instance.new("PointLight")
		l.Range = 8
		l.Parent = slot
	end
	avisar({ tipo = "chaves", n = rodada.entregues, total = NUM_CHAVES })
	if rodada.entregues >= NUM_CHAVES then
		som(SOM.porta, mapa.portaSaida, 1)
		TweenService:Create(mapa.portaSaida, TweenInfo.new(2.5, Enum.EasingStyle.Quad), {
			CFrame = mapa.portaSaida.CFrame * CFrame.new(0, 12.5, 0),
		}):Play()
		mapa.portaSaida.CanCollide = false
		avisar({ tipo = "grande", texto = "A PORTA ABRIU. FUJA." })
	end
end)

mapa.fuga.Touched:Connect(function(hit)
	local ch = hit.Parent
	local plr = ch and Players:GetPlayerFromCharacter(ch)
	if not plr or not rodada.ativa or rodada.participantes[plr] ~= "vivo" or rodada.entregues < NUM_CHAVES then
		return
	end
	rodada.participantes[plr] = "fugiu"
	local d = dados[plr]
	if d then
		d.fugas += 1
		local v = plr:FindFirstChild("leaderstats") and (plr :: any).leaderstats:FindFirstChild("Fugas")
		if v then
			v.Value = d.fugas
		end
	end
	darTinta(plr, 60)
	avisar({ tipo = "fugiu" }, plr)
	avisar({ tipo = "aviso", texto = plr.DisplayName .. " escapou do estúdio!" })
	task.delay(1.5, function()
		irParaLobby(plr)
	end)
end)

-- ===== IA do Borrão =====
local VISTA_ESCURO, VISTA_LANTERNA = 42, 95
local function enxerga(m: Model, alvo: BasePart): boolean
	local cab = m:FindFirstChild("Cabeca") :: BasePart?
	if not cab then
		return false
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { workspace:FindFirstChild("Estudio") :: Instance }
	local dir = alvo.Position - cab.Position
	local hit = workspace:Raycast(cab.Position, dir, params)
	return hit == nil
end

local function cicloMonstro(m: Model)
	local hum = m:FindFirstChildOfClass("Humanoid") :: Humanoid
	local raiz = m.PrimaryPart :: BasePart
	local caminho: { PathWaypoint } = {}
	local idx = 1
	local destino: Vector3? = nil
	local ultimoCalc = 0
	local alvoVisto: Player? = nil
	local vistoEm = 0
	local ultimaPoca = 0
	local assobio = som(SOM.assobio, raiz, 0.9, true)
	local passos = som(SOM.passos, raiz, 0.6, true)
	local conAnim = RunService.Heartbeat:Connect(function(dt)
		if m.Parent then
			Monstro.animar(m, dt, raiz.AssemblyLinearVelocity.Magnitude)
		end
	end)

	local function calcular(pos: Vector3)
		local path = PathfindingService:CreatePath({ AgentRadius = 2.2, AgentHeight = 11, AgentCanJump = false })
		local ok = pcall(function()
			path:ComputeAsync(raiz.Position, pos)
		end)
		if ok and path.Status == Enum.PathStatus.Success then
			caminho = path:GetWaypoints()
			idx = math.min(2, #caminho)
		else
			caminho = { PathWaypoint.new(pos) }
			idx = 1
		end
		destino = pos
		ultimoCalc = os.clock()
	end

	while m.Parent and rodada.ativa do
		local dt = task.wait(0.15)
		-- 1) escolher alvo
		local melhor: Player? = nil
		local melhorD = math.huge
		for _, p in vivos() do
			local ch = p.Character
			local r = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
			if r then
				local d = (r.Position - raiz.Position).Magnitude
				local escondido = ch:GetAttribute("Escondido")
				local foco = r:FindFirstChild("Lanterna") :: SpotLight?
				local alcance = if foco and foco.Enabled then VISTA_LANTERNA else VISTA_ESCURO
				if escondido then
					-- viu entrar no armário há pouco? vai lá e abre
					local entrou = ch:GetAttribute("EntrouEm") or 0
					if alvoVisto == p and entrou > vistoEm - 0.2 and os.clock() - vistoEm < 2.5 and d < melhorD then
						melhor, melhorD = p, d
					end
				elseif rodada.cacada or (d < alcance and enxerga(m, r)) then
					if d < melhorD then
						melhor, melhorD = p, d
					end
				end
			end
		end

		if melhor then
			alvoVisto = melhor
			if not (melhor.Character :: Model):GetAttribute("Escondido") then
				vistoEm = os.clock()
			end
			hum.WalkSpeed = if rodada.cacada then 20 else 17
			local r = (melhor.Character :: Model).HumanoidRootPart :: BasePart
			if melhorD < 5.5 then
				if (melhor.Character :: Model):GetAttribute("Escondido") then
					sairDoArmario(melhor) -- arranca do armário
				end
				pegar(melhor)
			elseif os.clock() - ultimoCalc > 0.6 or not destino or (destino - r.Position).Magnitude > 6 then
				-- linha reta se vê o alvo, caminho se não vê
				if enxerga(m, r) then
					caminho = { PathWaypoint.new(r.Position) }
					idx = 1
					destino = r.Position
					ultimoCalc = os.clock()
				else
					calcular(r.Position)
				end
			end
		else
			hum.WalkSpeed = 11
			if not destino or (raiz.Position - destino).Magnitude < 6 or os.clock() - ultimoCalc > 14 then
				-- patrulha: sala aleatória, com 40% de chance de ir para perto de alguém (ele "ouve")
				local alvoSala = mapa.celulas[math.random(1, #mapa.celulas)]
				local vs = vivos()
				if #vs > 0 and math.random() < 0.4 then
					local ch = vs[math.random(1, #vs)].Character
					local r = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
					if r then
						alvoSala = r.Position + Vector3.new(math.random(-25, 25), 0, math.random(-25, 25))
					end
				end
				calcular(alvoSala)
			end
		end

		-- 2) seguir o caminho
		local wp = caminho[idx]
		if wp then
			hum:MoveTo(wp.Position)
			local plano = Vector3.new(wp.Position.X - raiz.Position.X, 0, wp.Position.Z - raiz.Position.Z)
			if plano.Magnitude < 3 and idx < #caminho then
				idx += 1
			end
		end
		-- 3) poças de tinta e som
		if os.clock() - ultimaPoca > 1.4 and raiz.AssemblyLinearVelocity.Magnitude > 2 then
			ultimaPoca = os.clock()
			poca(raiz.Position, 2 + math.random() * 1.5)
		end
		if passos then
			passos.PlaybackSpeed = 0.6 + raiz.AssemblyLinearVelocity.Magnitude / 30
		end
		local _ = dt
	end
	conAnim:Disconnect()
	if assobio then
		assobio:Destroy()
	end
end

-- caçada: aviso de 5 segundos, luzes apagam, ele sabe onde todo mundo está por 14 s
local function cacada()
	if rodada.cacada or not rodada.ativa then
		return
	end
	avisar({ tipo = "cacada", seg = 5 })
	if rodada.monstro and rodada.monstro.PrimaryPart then
		som(SOM.cacada, rodada.monstro.PrimaryPart, 1)
	end
	task.wait(5)
	if not rodada.ativa then
		return
	end
	rodada.cacada = true
	lampadas(false)
	task.wait(14)
	rodada.cacada = false
	if rodada.ativa then
		lampadas(true)
		avisar({ tipo = "fimcacada" })
	end
end

-- ===== laço das rodadas =====
local function sorteiaSalas(n: number): { Vector3 }
	local l = table.clone(mapa.celulas)
	local r = {}
	while #r < n and #l > 0 do
		local c = table.remove(l, math.random(1, #l)) :: Vector3
		if (c - mapa.inicio).Magnitude > mapa.C * 1.5 then
			table.insert(r, c)
		end
	end
	return r
end

local function rodar()
	-- espera ter alguém
	while #Players:GetPlayers() == 0 do
		task.wait(1)
	end
	for t = INTERVALO, 1, -1 do
		avisar({ tipo = "intervalo", t = t })
		task.wait(1)
	end
	-- prepara
	rodada.ativa = true
	rodada.participantes = {}
	rodada.entregues = 0
	rodada.cacada = false
	rodada.inicio = os.clock()
	lampadas(true)
	for _, s in mapa.slots do
		s.Color = Color3.fromRGB(20, 20, 20)
		for _, l in s:GetChildren() do
			l:Destroy()
		end
	end
	mapa.portaSaida.CFrame =
		CFrame.new(mapa.inicio - Vector3.new(mapa.C / 2, 0, 0) + Vector3.new(0, mapa.portaSaida.Size.Y / 2, 0))
	mapa.portaSaida.CanCollide = true
	for _, k in sorteiaSalas(NUM_CHAVES) do
		chaveModelo(k + Vector3.new(math.random(-8, 8), 0, math.random(-8, 8)))
	end
	for _, p in Players:GetPlayers() do
		local ch = p.Character
		local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
		if raiz then
			rodada.participantes[p] = "vivo"
			ch:SetAttribute("Carregando", nil)
			ch:SetAttribute("Bateria", 100)
			raiz.Anchored = false
			raiz.CFrame = CFrame.new(mapa.inicio + Vector3.new(math.random(-6, 6), 4, math.random(-6, 6)))
		end
	end
	avisar({ tipo = "inicio", total = NUM_CHAVES })
	task.wait(8)
	if rodada.ativa then
		local m = Monstro.criar(mapa.fim)
		rodada.monstro = m
		avisar({ tipo = "grande", texto = "ELE ACORDOU." })
		task.spawn(cicloMonstro, m)
	end
	local proxCacada = os.clock() + math.random(55, 80)
	-- acompanha
	while true do
		task.wait(1)
		local restam = 0
		for p, st in rodada.participantes do
			if st == "vivo" and p.Parent then
				restam += 1
			end
		end
		local tempo = os.clock() - rodada.inicio
		avisar({ tipo = "tempo", resta = math.max(0, math.floor(TEMPO_RODADA - tempo)) })
		if restam == 0 or tempo > TEMPO_RODADA then
			break
		end
		if os.clock() > proxCacada then
			proxCacada = os.clock() + math.random(60, 90)
			task.spawn(cacada)
		end
	end
	-- fim
	rodada.ativa = false
	rodada.cacada = false
	local fugiram = 0
	for p, st in rodada.participantes do
		if st == "fugiu" then
			fugiram += 1
		elseif st == "vivo" and p.Parent then
			irParaLobby(p)
		end
		if p.Parent then
			darTinta(p, 5) -- participação
		end
	end
	avisar({ tipo = "fim", fugiram = fugiram })
	if rodada.monstro then
		Monstro.remover(rodada.monstro)
		rodada.monstro = nil
	end
	for _, k in rodada.chaves do
		k:Destroy()
	end
	rodada.chaves = {}
	-- destrava armários que ficaram ocupados (gente que saiu do jogo ou rodada que acabou com alguém dentro)
	for _, a in mapa.armarios do
		a:SetAttribute("Ocupado", nil)
		local pp = (a:FindFirstChild("Porta") :: BasePart):FindFirstChildOfClass("ProximityPrompt") :: ProximityPrompt
		pp.Enabled = true
	end
	lampadas(true)
	task.wait(4)
end

task.spawn(function()
	while true do
		local ok, err = pcall(rodar)
		if not ok then
			warn("[Borrao] rodada falhou:", err)
			rodada.ativa = false
			task.wait(3)
		end
	end
end)

--!strict
-- Motor de massa: comprar -> render -> alimentar (dobra) -> renascer. Um servidor, um lote por jogador.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local DSS = game:GetService("DataStoreService")
local MPS = game:GetService("MarketplaceService")
local Lighting = game:GetService("Lighting")

local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))

local Acao = Instance.new("RemoteFunction")
Acao.Name = "Acao"
Acao.Parent = RS
local Estado = Instance.new("RemoteEvent")
Estado.Name = "Estado"
Estado.Parent = RS
local Fala = Instance.new("RemoteEvent")
Fala.Name = "Fala"
Fala.Parent = RS

local okStore, Store = pcall(function()
	return DSS:GetDataStore("save_v1_" .. Cfg.Id)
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

type Dados = { moedas: number, renascimentos: number, itens: { [string]: number }, boostAte: number, visto: number }
local dados: { [Player]: Dados } = {}
local lotes: { [Player]: Model } = {}
local ultimoPedido: { [Player]: number } = {}
local porId = {}
for _, it in Cfg.Itens do
	porId[it.id] = it
end

-- ---------- mundo ----------
-- luz, névoa e pós-efeitos ficam no Cinema.server.luau
local _ = Lighting
local Construir = require(script.Parent:WaitForChild("Construir"))
local chao = Instance.new("Part")
chao.Name = "Chao"
chao.Anchored = true
chao.Size = Vector3.new(700, 4, 700)
chao.Position = Vector3.new(0, -2, 0)
chao.Material = Enum.Material.Grass
chao.Color = Cfg.Chao
chao.Parent = workspace
local spawnLoc = Instance.new("SpawnLocation")
spawnLoc.Anchored = true
spawnLoc.Size = Vector3.new(12, 1, 12)
spawnLoc.Position = Vector3.new(0, 0.5, 0)
spawnLoc.Material = Enum.Material.SmoothPlastic
spawnLoc.Color = Color3.fromRGB(245, 245, 245)
spawnLoc.Parent = workspace

local LADO = 60
local vagas: { Player? } = table.create(12)

local function centroDoLote(i: number): Vector3
	local ang = (i - 1) / 12 * math.pi * 2
	return Vector3.new(math.cos(ang) * 170, 0, math.sin(ang) * 170)
end

local function criarLote(plr: Player): Model
	local idx = 1
	for i = 1, 12 do
		if vagas[i] == nil then
			idx = i
			break
		end
	end
	vagas[idx] = plr
	local m = Instance.new("Model")
	m.Name = "Lote_" .. plr.UserId
	m:SetAttribute("Vaga", idx)
	local base = Instance.new("Part")
	base.Name = "Base"
	base.Anchored = true
	base.Size = Vector3.new(LADO, 1, LADO)
	base.Position = centroDoLote(idx) + Vector3.new(0, 0.5, 0)
	base.Material = Enum.Material.Ground
	base.Color = Cfg.Chao:Lerp(Color3.new(1, 1, 1), 0.18)
	base.Parent = m
	for _, d in { Vector3.new(1, 0, 0), Vector3.new(-1, 0, 0), Vector3.new(0, 0, 1), Vector3.new(0, 0, -1) } do
		local c = Instance.new("Part")
		c.Anchored = true
		c.Material = Enum.Material.Wood
		c.Color = Color3.fromRGB(120, 84, 56)
		c.Size = if d.X ~= 0 then Vector3.new(1, 3, LADO) else Vector3.new(LADO, 3, 1)
		c.Position = base.Position + d * (LADO / 2) + Vector3.new(0, 2, 0)
		c.CanCollide = false
		c.Parent = m
	end
	local placa = Instance.new("BillboardGui")
	placa.Size = UDim2.fromOffset(240, 50)
	placa.StudsOffset = Vector3.new(0, 14, 0)
	placa.AlwaysOnTop = false
	placa.Parent = base
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = Color3.new(1, 1, 1)
	t.TextStrokeTransparency = 0.3
	t.Text = plr.DisplayName
	t.Parent = placa
	m.PrimaryPart = base
	m.Parent = workspace
	Construir.animar(m, 2.2)
	return m
end

-- avisa outros scripts do servidor (missões) do que o jogador fez
local Evento = Instance.new("BindableEvent")
Evento.Name = "EventoJogador"
Evento.Parent = game:GetService("ServerScriptService")

local function bicho(it, pos: Vector3): Model
	local m = Instance.new("Model")
	m.Name = it.id
	local corpo = Instance.new("Part")
	corpo.Name = "Corpo"
	corpo.Shape = Enum.PartType.Ball
	corpo.Size = Vector3.one * it.tam
	corpo.Color = it.cor
	corpo.Material = Enum.Material.SmoothPlastic
	corpo.Anchored = true
	corpo.CanCollide = false
	corpo.Position = pos + Vector3.new(0, it.tam / 2 + 1, 0)
	corpo.Parent = m
	local cab = corpo:Clone()
	cab.Name = "Cabeca"
	cab.Size = Vector3.one * it.tam * 0.62
	cab.Position = corpo.Position + Vector3.new(0, it.tam * 0.55, it.tam * 0.38)
	cab.Parent = m
	for _, x in { -1, 1 } do
		local olho = Instance.new("Part")
		olho.Shape = Enum.PartType.Ball
		olho.Size = Vector3.one * it.tam * 0.13
		olho.Color = Color3.new(0, 0, 0)
		olho.Material = Enum.Material.SmoothPlastic
		olho.Anchored = true
		olho.CanCollide = false
		olho.Position = cab.Position + Vector3.new(x * it.tam * 0.15, it.tam * 0.06, it.tam * 0.27)
		olho.Parent = m
		local orelha = Instance.new("Part")
		orelha.Size = Vector3.new(it.tam * 0.18, it.tam * 0.26, it.tam * 0.1)
		orelha.Color = it.cor:Lerp(Color3.new(0, 0, 0), 0.25)
		orelha.Material = Enum.Material.SmoothPlastic
		orelha.Anchored = true
		orelha.CanCollide = false
		orelha.Position = cab.Position + Vector3.new(x * it.tam * 0.2, it.tam * 0.33, 0)
		orelha.Parent = m
	end
	local function peca(nome: string, tam: Vector3, desloc: Vector3, cor: Color3, bola: boolean?)
		local p = Instance.new("Part")
		p.Name = nome
		p.Shape = if bola then Enum.PartType.Ball else Enum.PartType.Block
		p.Size = tam
		p.Color = cor
		p.Material = Enum.Material.SmoothPlastic
		p.Anchored = true
		p.CanCollide = false
		p.Position = corpo.Position + desloc
		p.Parent = m
	end
	local t = it.tam
	local escuro = it.cor:Lerp(Color3.new(0, 0, 0), 0.3)
	peca(
		"Focinho",
		Vector3.one * t * 0.26,
		Vector3.new(0, t * 0.48, t * 0.7),
		it.cor:Lerp(Color3.new(1, 1, 1), 0.45),
		true
	)
	peca("Nariz", Vector3.one * t * 0.1, Vector3.new(0, t * 0.52, t * 0.83), Color3.new(0, 0, 0), true)
	peca("Rabo", Vector3.new(t * 0.14, t * 0.14, t * 0.5), Vector3.new(0, t * 0.15, -t * 0.62), escuro)
	for _, x in { -1, 1 } do
		for _, z in { -1, 1 } do
			peca(
				"Pata",
				Vector3.new(t * 0.2, t * 0.4, t * 0.2),
				Vector3.new(x * t * 0.25, -t * 0.5, z * t * 0.22),
				escuro
			)
		end
	end
	m.PrimaryPart = corpo
	return m
end

local function redesenhar(plr: Player)
	local lote, d = lotes[plr], dados[plr]
	if not lote or not d then
		return
	end
	local velho = lote:FindFirstChild("Bichos")
	local jaTinha: { [string]: boolean } = {}
	if velho then
		for _, b in velho:GetChildren() do
			jaTinha[b.Name] = true
		end
		velho:Destroy()
	end
	local pasta = Instance.new("Folder")
	pasta.Name = "Bichos"
	pasta.Parent = lote
	local base = lote.PrimaryPart :: BasePart
	local n = 0
	for _, it in Cfg.Itens do
		for k = 1, math.min(d.itens[it.id] or 0, 6) do -- ate 6 de cada aparecem; o resto conta na renda
			local col, lin = n % 7, n // 7
			local b = bicho(it, base.Position + Vector3.new(-24 + col * 8, 0, -24 + lin * 8))
			b.Name = it.id .. "_" .. k
			b.Parent = pasta
			if velho and not jaTinha[b.Name] then
				Construir.animar(b, 0.9) -- só o bicho novo chega montando
			end
			n += 1
		end
	end
end

-- ---------- regras ----------
local function custoDe(it, tenho: number): number
	return math.floor(it.custo * 1.15 ^ tenho)
end

local function custoRenascer(d: Dados): number
	return Cfg.RenascerBase * 4 ^ d.renascimentos
end

local function temPasse(plr: Player, id: number): boolean
	if id == 0 then
		return false
	end
	local ok, tem = pcall(MPS.UserOwnsGamePassAsync, MPS, plr.UserId, id)
	return ok and tem
end

local passeCache: { [Player]: { dobro: boolean, auto: boolean } } = {}

local function rendaPorSegundo(plr: Player): number
	local d = dados[plr]
	local r = 0
	for id, q in d.itens do
		local it = porId[id]
		if it then
			r += it.renda * q * 2 ^ (q // 25) * (if workspace:GetAttribute("ItemDoDia") == id then 3 else 1) -- marco: a cada 25 do mesmo, a renda dele dobra, sem limite
		end
	end
	r *= 1 + d.renascimentos * Cfg.BonusRenascer
	r *= ((plr:GetAttribute("Mult") :: number?) or 1) * ((plr:GetAttribute("MultVip") :: number?) or 1) -- talentos e outros bônus externos
	r *= (plr:GetAttribute("MultReliquia") :: number?) or 1 -- relíquia do pedestal (Reliquia.server.luau)
	r *= (plr:GetAttribute("MultMundo") :: number?) or 1 -- mundos destravados (Mundos.server.luau)
	local p = passeCache[plr]
	if p and p.dobro then
		r *= 2
	end
	if os.time() < ((plr:GetAttribute("TurboAte") :: number?) or 0) then -- turbo comprado: x2 por 10 minutos
		r *= 2
	end
	if os.time() < ((workspace:GetAttribute("BoostServidorAte") :: number?) or 0) then -- alguém pagou x2 para o servidor todo
		r *= 2
	end
	if os.time() < d.boostAte or (p and p.auto) then
		r *= 2
	end
	return r
end

local function enviar(plr: Player)
	local d = dados[plr]
	if d then
		Estado:FireClient(plr, {
			moedas = d.moedas,
			renascimentos = d.renascimentos,
			itens = d.itens,
			boost = math.max(0, d.boostAte - os.time()),
			renda = rendaPorSegundo(plr),
			custoRenascer = custoRenascer(d),
		})
	end
end

local function limpo(v: any): Dados
	local d: Dados = { moedas = 25, renascimentos = 0, itens = {}, boostAte = 0, visto = os.time() }
	if type(v) == "table" then
		d.moedas = tonumber(v.moedas) or 25
		d.renascimentos = tonumber(v.renascimentos) or 0
		d.visto = tonumber(v.visto) or os.time()
		if type(v.itens) == "table" then
			for id, q in v.itens do
				if porId[id] and type(q) == "number" then
					d.itens[id] = math.floor(q)
				end
			end
		end
	end
	return d
end

local function salvar(plr: Player)
	local d = dados[plr]
	if d and okStore then
		d.visto = os.time()
		if not plr:GetAttribute("SemSave_" .. script.Name) then
			pcall(function()
				gravar(
					Store,
					"u" .. plr.UserId,
					{ moedas = d.moedas, renascimentos = d.renascimentos, itens = d.itens, visto = d.visto }
				)
			end)
		end
	end
end

Players.PlayerAdded:Connect(function(plr)
	local salvo
	if okStore then
		local okCarga = pcall(function()
			salvo = Store:GetAsync("u" .. plr.UserId)
		end)
		if not okCarga then
			plr:SetAttribute("SemSave_" .. script.Name, true) -- não salvar por cima do que não carregou
		end
	end
	local d = limpo(salvo)
	dados[plr] = d
	passeCache[plr] =
		{ dobro = temPasse(plr, Cfg.Passes.RendaDobrada), auto = temPasse(plr, Cfg.Passes.AlimentarAutomatico) }
	local fora = math.clamp(os.time() - d.visto, 0, 4 * 3600) -- renda fora do jogo: ate 4 horas, a 25%
	d.moedas += math.floor(rendaPorSegundo(plr) * fora * 0.25)
	local ls = Instance.new("Folder")
	ls.Name = "leaderstats"
	local a = Instance.new("NumberValue")
	a.Name = Cfg.Renascer.en
	a.Value = d.renascimentos
	a.Parent = ls
	ls.Parent = plr
	lotes[plr] = criarLote(plr)
	redesenhar(plr)
	plr.CharacterAdded:Connect(function(ch)
		task.wait(0.2)
		local base = lotes[plr] and lotes[plr].PrimaryPart
		if base then
			ch:PivotTo(CFrame.new(base.Position + Vector3.new(0, 6, LADO / 2 - 6)))
		end
	end)
	if plr.Character then
		plr.Character:PivotTo(
			CFrame.new((lotes[plr].PrimaryPart :: BasePart).Position + Vector3.new(0, 6, LADO / 2 - 6))
		)
	end
	enviar(plr)
end)

Players.PlayerRemoving:Connect(function(plr)
	salvar(plr)
	local lote = lotes[plr]
	if lote then
		vagas[lote:GetAttribute("Vaga")] = nil
		lote:Destroy()
	end
	dados[plr], lotes[plr], passeCache[plr], ultimoPedido[plr] = nil, nil, nil, nil
end)

game:BindToClose(function()
	for _, plr in Players:GetPlayers() do
		salvar(plr)
	end
end)

-- Fala do bicho: tenta a geração de texto do Roblox (resposta curta, sem texto do jogador); se falhar, usa a frase fixa.
local gerador: any = nil
pcall(function()
	gerador = Instance.new("TextGenerator")
	gerador.SystemPrompt =
		"You are a cute wild animal in a kids game. Reply with ONE short, friendly sentence of at most 10 words. No questions, no personal topics."
	gerador.Temperature = 0.9
	gerador.Parent = workspace
end)
local ultimaIA = 0
local function falar(plr: Player, lista: { string }, pt: boolean)
	local reserva = lista[math.random(#lista)]
	if not gerador or os.clock() - ultimaIA < 1 then -- no máximo 1 pedido por segundo no servidor
		Fala:FireClient(plr, reserva)
		return
	end
	ultimaIA = os.clock()
	task.spawn(function()
		local d = dados[plr]
		local total = 0
		if d then
			for _, q in d.itens do
				total += q
			end
		end
		local ok, r = pcall(function()
			return gerador:GenerateTextAsync({
				UserPrompt = "The player just fed the group. The group has "
					.. total
					.. " members. Say thanks in "
					.. (if pt then "Brazilian Portuguese" else "English")
					.. ".",
				MaxTokens = 30,
			})
		end)
		local txt = if ok and r and type(r.GeneratedText) == "string" then r.GeneratedText else ""
		if #txt < 2 or #txt > 90 then
			txt = reserva
		end
		if plr.Parent then
			Fala:FireClient(plr, txt)
		end
	end)
end

Acao.OnServerInvoke = function(plr: Player, tipo: any, arg: any): any
	local d = dados[plr]
	local agora = os.clock()
	if not d or agora - (ultimoPedido[plr] or 0) < 0.08 then -- trava contra spam
		return false
	end
	ultimoPedido[plr] = agora
	if tipo == "comprar" and type(arg) == "string" and porId[arg] then
		local c = custoDe(porId[arg], d.itens[arg] or 0)
		if d.moedas >= c then
			d.moedas -= c
			d.itens[arg] = (d.itens[arg] or 0) + 1
			Evento:Fire(plr, "comprar")
			redesenhar(plr)
			enviar(plr)
			return true
		end
	elseif tipo == "alimentar" then
		if os.time() >= d.boostAte then
			d.boostAte = os.time() + Cfg.BoostSegundos
			Evento:Fire(plr, "alimentar")
			local pt = string.sub(plr.LocaleId, 1, 2) == "pt"
			local lista = if pt then Cfg.Falas.pt else Cfg.Falas.en
			falar(plr, lista, pt)
			enviar(plr)
			return true
		end
	elseif tipo == "renascer" then
		local c = custoRenascer(d)
		if d.moedas >= c then
			d.moedas, d.itens, d.boostAte = 25, {}, 0
			d.renascimentos += 1
			Evento:Fire(plr, "renascer")
			local ls = plr:FindFirstChild("leaderstats")
			local v = ls and ls:FindFirstChild(Cfg.Renascer.en)
			if v then
				(v :: NumberValue).Value = d.renascimentos
			end
			redesenhar(plr)
			enviar(plr)
			return true
		end
	elseif tipo == "estado" then
		enviar(plr)
		return true
	end
	return false
end

-- compras em Robux: pacotes de moedas valem minutos de renda (sem sorteio)
local minutos = { Moedas0 = 3, Moedas1 = 10, Moedas2 = 60, Moedas3 = 400, Moedas4 = 1500, Moedas5 = 5000 }
-- presente: o comprador escolhe antes quem recebe
local PresenteAlvo = Instance.new("RemoteEvent")
PresenteAlvo.Name = "PresenteAlvo"
PresenteAlvo.Parent = RS
local Avisar = Instance.new("RemoteEvent")
Avisar.Name = "AvisoLoja"
Avisar.Parent = RS
local alvoPresente: { [Player]: number } = {}
PresenteAlvo.OnServerEvent:Connect(function(plr, userId: any)
	if type(userId) == "number" then
		alvoPresente[plr] = userId
	end
end)

local function dar(plr: Player, min: number)
	dados[plr].moedas += math.max(500, math.floor(rendaPorSegundo(plr) * 60 * min))
	enviar(plr)
	salvar(plr)
end

MPS.ProcessReceipt = function(info)
	local plr = Players:GetPlayerByUserId(info.PlayerId)
	if not plr or not dados[plr] then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	local sss = game:GetService("ServerScriptService")
	if info.ProductId ~= 0 and info.ProductId == sss:GetAttribute("ProdutoGiros") then -- 3 giros da roleta
		(sss:WaitForChild("DarGiros") :: BindableEvent):Fire(plr, 3)
		return Enum.ProductPurchaseDecision.PurchaseGranted
	end
	for nome, id in Cfg.Produtos do
		if id ~= 0 and id == info.ProductId then
			if minutos[nome] then
				dar(plr, minutos[nome])
			elseif nome == "Inicial" then -- oferta de entrada: 2 horas de renda + 25 minutos de turbo
				dar(plr, 120)
				plr:SetAttribute("TurboAte", math.max(os.time(), (plr:GetAttribute("TurboAte") :: number?) or 0) + 1500)
			elseif nome == "Turbo" then
				plr:SetAttribute("TurboAte", math.max(os.time(), (plr:GetAttribute("TurboAte") :: number?) or 0) + 600)
			elseif nome == "BoostServidor" then
				workspace:SetAttribute(
					"BoostServidorAte",
					math.max(os.time(), (workspace:GetAttribute("BoostServidorAte") :: number?) or 0) + 600
				)
				Avisar:FireAllClients("servidor", plr.DisplayName)
			elseif nome == "Presente" then -- 90 minutos de renda para outro jogador
				local alvo = Players:GetPlayerByUserId(alvoPresente[plr] or 0)
				if alvo and alvo ~= plr and dados[alvo] then
					dar(alvo, 90)
					Avisar:FireClient(alvo, "recebeu", plr.DisplayName)
					Avisar:FireClient(plr, "enviou", alvo.DisplayName)
				else
					dar(plr, 90) -- o amigo saiu: o presente fica com quem comprou
				end
			else
				return Enum.ProductPurchaseDecision.NotProcessedYet
			end
			enviar(plr)
			return Enum.ProductPurchaseDecision.PurchaseGranted
		end
	end
	return Enum.ProductPurchaseDecision.NotProcessedYet
end
MPS.PromptGamePassPurchaseFinished:Connect(function(plr, id, comprou)
	if comprou and passeCache[plr] then
		passeCache[plr].dobro = passeCache[plr].dobro or id == Cfg.Passes.RendaDobrada
		passeCache[plr].auto = passeCache[plr].auto or id == Cfg.Passes.AlimentarAutomatico
	end
end)

-- outros scripts do servidor dão moedas por aqui (minutos de renda, com piso)
-- outros scripts gastam moedas por aqui (devolve true se tinha saldo)
local Gastar = Instance.new("BindableFunction")
Gastar.Name = "Gastar"
Gastar.Parent = game:GetService("ServerScriptService")
Gastar.OnInvoke = function(plr: Player, valor: number): boolean
	local d = dados[plr]
	if d and valor > 0 and d.moedas >= valor then
		d.moedas -= valor
		enviar(plr)
		return true
	end
	return false
end

local Dar = Instance.new("BindableEvent")
Dar.Name = "DarMinutos"
Dar.Parent = game:GetService("ServerScriptService")
Dar.Event:Connect(function(plr: Player, min: number)
	local d = dados[plr]
	if d then
		d.moedas += math.max(100, math.floor(rendaPorSegundo(plr) * 60 * min))
		enviar(plr)
	end
end)

local tique = 0
while true do
	task.wait(1)
	tique += 1
	for plr, d in dados do
		d.moedas += rendaPorSegundo(plr)
		enviar(plr)
		if tique % 60 == 0 then
			task.spawn(salvar, plr)
		end
	end
end

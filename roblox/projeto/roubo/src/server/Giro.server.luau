--!strict
-- ROLETA COM REVELAÇÃO DE CINEMA (do reel "Opus 5.5 criando animações no Roblox Studio", de jaosalgado_):
-- uma fita de prêmios corre e desacelera; prêmio lendário ou mítico ganha uma cena de revelação.
-- 1 giro grátis a cada 4 horas; pacote de 3 giros por Robux (PRODUTO_GIROS); lendário garantido a cada 50 giros.
-- O servidor sorteia e entrega; o cliente só mostra a animação.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SSS = game:GetService("ServerScriptService")
local DSS = game:GetService("DataStoreService")
local MPS = game:GetService("MarketplaceService")

local PRODUTO_GIROS = 0 -- id do produto "3 giros" (criar no painel do jogo e colar aqui)
local CUIDA_DO_RECIBO = false -- true só nos jogos sem loja própria (aí este script processa a compra)
local GRATIS_A_CADA = 4 * 3600
local GARANTIA = 50

-- prêmios: moedas (onde o jogo tem moedas) e auras que ficam no personagem para sempre
local PREMIOS = {
	{ id = "moedas1", pt = "Saco de Moedas", en = "Coin Bag", rar = "Comum", peso = 400, moedas = 1 },
	{ id = "rastroAzul", pt = "Rastro Azul", en = "Blue Trail", rar = "Comum", peso = 260, aura = "rastroAzul" },
	{ id = "moedas2", pt = "Baú de Moedas", en = "Coin Chest", rar = "Incomum", peso = 170, moedas = 4 },
	{ id = "auraGelo", pt = "Aura de Gelo", en = "Frost Aura", rar = "Raro", peso = 90, aura = "gelo" },
	{ id = "auraRaio", pt = "Aura do Raio", en = "Thunder Aura", rar = "Épico", peso = 50, aura = "raio" },
	{ id = "serpente", pt = "Serpente de Fogo", en = "Fire Serpent", rar = "Lendário", peso = 9, aura = "fogo" },
	{ id = "dragao", pt = "Dragão Celestial", en = "Celestial Dragon", rar = "Mítico", peso = 1, aura = "celestial" },
}
local AURAS = {
	rastroAzul = { cor = Color3.fromRGB(80, 170, 255), rastro = true },
	gelo = { cor = Color3.fromRGB(150, 230, 255) },
	raio = { cor = Color3.fromRGB(190, 120, 255) },
	fogo = { cor = Color3.fromRGB(255, 90, 30), fogo = true },
	celestial = { cor = Color3.fromRGB(255, 230, 140), fogo = true },
}

local ok, Store = pcall(function()
	return DSS:GetDataStore("giro_v1")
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

type D = { prox: number, giros: number, pity: number, auras: { [string]: boolean }, ativa: string? }
local dados: { [Player]: D } = {}
local semSave: { [Player]: boolean } = {}

local function vestir(plr: Player)
	local d, ch = dados[plr], plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart")
	if not d or not raiz then
		return
	end
	local velha = raiz:FindFirstChild("AuraGiro")
	if velha then
		velha:Destroy()
	end
	local a = d.ativa and AURAS[d.ativa]
	if not a then
		return
	end
	local pasta = Instance.new("Folder")
	pasta.Name = "AuraGiro"
	pasta.Parent = raiz
	local at0 = Instance.new("Attachment")
	at0.Position = Vector3.new(0, 1.2, 0)
	at0.Parent = raiz
	at0:SetAttribute("Giro", true)
	local at1 = Instance.new("Attachment")
	at1.Position = Vector3.new(0, -1.6, 0)
	at1.Parent = raiz
	at1:SetAttribute("Giro", true)
	if a.rastro then
		local t = Instance.new("Trail")
		t.Attachment0, t.Attachment1 = at0, at1
		t.Color = ColorSequence.new(a.cor)
		t.LightEmission = 1
		t.Lifetime = 0.5
		t.Transparency = NumberSequence.new(0.2, 1)
		t.Parent = pasta
		return
	end
	local p = Instance.new("ParticleEmitter")
	p.Color = ColorSequence.new(a.cor, Color3.new(1, 1, 1))
	p.LightEmission = 1
	p.Size = if a.fogo then NumberSequence.new(1.4, 0) else NumberSequence.new(0.5, 0)
	p.Transparency = NumberSequence.new(0.2, 1)
	p.Lifetime = NumberRange.new(0.6, 1.1)
	p.Rate = if a.fogo then 45 else 25
	p.Speed = if a.fogo then NumberRange.new(3, 6) else NumberRange.new(1, 2.5)
	p.Acceleration = if a.fogo then Vector3.new(0, 6, 0) else Vector3.zero
	p.SpreadAngle = Vector2.new(180, 180)
	p.Parent = at1
	local l = Instance.new("PointLight")
	l.Color, l.Range, l.Brightness = a.cor, 12, 2
	l.Parent = at0
	-- limpa os pedaços presos à raiz quando trocar de aura
	pasta.Destroying:Connect(function()
		at0:Destroy()
		at1:Destroy()
	end)
end

local Giro = Instance.new("RemoteFunction")
Giro.Name = "Giro"
Giro.Parent = RS
local EstadoGiro = Instance.new("RemoteEvent")
EstadoGiro.Name = "EstadoGiro"
EstadoGiro.Parent = RS

local function info(plr: Player): any
	local d = dados[plr]
	if not d then
		return nil
	end
	local lista = {}
	for id in d.auras do
		table.insert(lista, id)
	end
	return {
		giros = d.giros,
		prox = d.prox,
		agora = os.time(),
		pity = d.pity,
		garantia = GARANTIA,
		auras = lista,
		ativa = d.ativa,
		produto = PRODUTO_GIROS,
	}
end
local function salvar(plr: Player)
	local d = dados[plr]
	if d and ok and not semSave[plr] then
		gravar("u" .. plr.UserId, d)
	end
end

local function sortear(d: D)
	d.pity += 1
	if d.pity >= GARANTIA then
		d.pity = 0
		return PREMIOS[6]
	end
	local total = 0
	for _, p in PREMIOS do
		total += p.peso
	end
	local r = math.random() * total
	for _, p in PREMIOS do
		r -= p.peso
		if r <= 0 then
			if p.rar == "Lendário" or p.rar == "Mítico" then
				d.pity = 0
			end
			return p
		end
	end
	return PREMIOS[1]
end

local ultimo: { [Player]: number } = {}
Giro.OnServerInvoke = function(plr: Player, acao: string, arg: any): any
	local d = dados[plr]
	if not d then
		return nil
	end
	if acao == "info" then
		return info(plr)
	elseif acao == "vestir" then
		if type(arg) == "string" and (d.auras[arg] or arg == "") then
			d.ativa = if arg == "" then nil else arg
			vestir(plr)
		end
		return info(plr)
	elseif acao == "girar" then
		if os.clock() - (ultimo[plr] or 0) < 6 then -- a animação dura uns 6 segundos
			return nil
		end
		local agora = os.time()
		if agora >= d.prox then
			d.prox = agora + GRATIS_A_CADA
		elseif d.giros > 0 then
			d.giros -= 1
		else
			return nil
		end
		ultimo[plr] = os.clock()
		local p = sortear(d)
		if p.moedas then
			local dm = SSS:FindFirstChild("DarMinutos") :: BindableEvent?
			local dc = SSS:FindFirstChild("DarMoedas") :: BindableEvent?
			if dm then
				dm:Fire(plr, p.moedas * 5) -- motor: minutos de renda
			elseif dc then
				dc:Fire(plr, p.moedas * 150)
			else
				d.giros += 1 -- jogo sem moedas: o prêmio vira mais um giro
			end
		elseif p.aura then
			d.auras[p.aura] = true
			if p.rar ~= "Comum" or not d.ativa then
				d.ativa = p.aura
			end
			task.delay(if p.rar == "Lendário" or p.rar == "Mítico" then 7 else 5, vestir, plr)
		end
		task.spawn(salvar, plr)
		local i = table.find(PREMIOS, p)
		return { premio = i, lista = PREMIOS, estado = info(plr) }
	end
	return nil
end

Players.PlayerAdded:Connect(function(plr)
	local d: D = { prox = 0, giros = 0, pity = 0, auras = {}, ativa = nil }
	if ok then
		local v
		local okc = pcall(function()
			v = Store:GetAsync("u" .. plr.UserId)
		end)
		semSave[plr] = not okc
		if type(v) == "table" then
			d.prox = tonumber(v.prox) or 0
			d.giros = tonumber(v.giros) or 0
			d.pity = tonumber(v.pity) or 0
			d.auras = if type(v.auras) == "table" then v.auras else {}
			d.ativa = if type(v.ativa) == "string" then v.ativa else nil
		end
	end
	dados[plr] = d
	plr.CharacterAdded:Connect(function()
		task.wait(0.5)
		vestir(plr)
	end)
	if plr.Character then
		vestir(plr)
	end
	EstadoGiro:FireClient(plr, info(plr))
end)
Players.PlayerRemoving:Connect(function(plr)
	salvar(plr)
	dados[plr], semSave[plr], ultimo[plr] = nil, nil, nil
end)

-- compra de giros: o script da loja (que cuida dos recibos) chama DarGiros quando o produto é este
SSS:SetAttribute("ProdutoGiros", PRODUTO_GIROS)
local DarGiros = Instance.new("BindableEvent")
DarGiros.Name = "DarGiros"
DarGiros.Parent = SSS
DarGiros.Event:Connect(function(plr: Player, n: number)
	local d = dados[plr]
	if d then
		d.giros += n
		task.spawn(salvar, plr)
		EstadoGiro:FireClient(plr, info(plr))
	end
end)

if CUIDA_DO_RECIBO then
	MPS.ProcessReceipt = function(rec)
		local plr = Players:GetPlayerByUserId(rec.PlayerId)
		if not plr or not dados[plr] then
			return Enum.ProductPurchaseDecision.NotProcessedYet
		end
		if PRODUTO_GIROS ~= 0 and rec.ProductId == PRODUTO_GIROS then
			DarGiros:Fire(plr, 3)
			return Enum.ProductPurchaseDecision.PurchaseGranted
		end
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
end

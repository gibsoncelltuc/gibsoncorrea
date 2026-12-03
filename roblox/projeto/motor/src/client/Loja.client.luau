--!strict
-- Loja do jogo no estilo dos líderes: oferta de entrada, escada de pacotes, turbo, boost do servidor,
-- presente para amigo, passes e VIP. Só aparece o que tiver id preenchido na configuração do jogo.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local MPS = game:GetService("MarketplaceService")

local plr = Players.LocalPlayer
local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local PresenteAlvo = RS:WaitForChild("PresenteAlvo") :: RemoteEvent
local Aviso = RS:WaitForChild("AvisoLoja") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"
local function T(pt: string, en: string): string
	return if PT then pt else en
end

local PRODUTOS = {
	{
		"Inicial",
		T("🎁 OFERTA DE ENTRADA: 2 horas de renda + turbo", "🎁 STARTER OFFER: 2 hours of income + turbo"),
		Color3.fromRGB(255, 87, 34),
	},
	{ "Turbo", T("⚡ Turbo x2 por 10 minutos", "⚡ x2 Turbo for 10 minutes"), Color3.fromRGB(3, 169, 244) },
	{
		"BoostServidor",
		T("🌟 x2 para o SERVIDOR TODO (10 min)", "🌟 x2 for the WHOLE SERVER (10 min)"),
		Color3.fromRGB(156, 39, 176),
	},
	{ "Moedas0", T("3 minutos de renda", "3 minutes of income"), Color3.fromRGB(76, 175, 80) },
	{ "Moedas1", T("10 minutos de renda", "10 minutes of income"), Color3.fromRGB(76, 175, 80) },
	{ "Moedas2", T("1 hora de renda", "1 hour of income"), Color3.fromRGB(67, 160, 71) },
	{ "Moedas3", T("6 horas de renda", "6 hours of income"), Color3.fromRGB(56, 142, 60) },
	{ "Moedas4", T("1 dia de renda", "1 day of income"), Color3.fromRGB(46, 125, 50) },
	{ "Moedas5", T("3 dias de renda", "3 days of income"), Color3.fromRGB(27, 94, 32) },
}
local PASSES = {
	{
		"VIP",
		T("👑 VIP: +50% de renda e nome dourado", "👑 VIP: +50% income and golden name"),
		Color3.fromRGB(255, 193, 7),
	},
	{ "RendaDobrada", T("💰 Renda em dobro PARA SEMPRE", "💰 Double income FOREVER"), Color3.fromRGB(255, 160, 0) },
	{ "AlimentarAutomatico", T("🤖 Ação automática", "🤖 Auto action"), Color3.fromRGB(0, 150, 136) },
}

local gui = Instance.new("ScreenGui")
gui.Name = "Loja"
gui.ResetOnSpawn = false
gui.DisplayOrder = 7
gui.Parent = plr:WaitForChild("PlayerGui")

local function cantos(o: Instance)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 12)
	c.Parent = o
end
local function botao(pai: Instance, txt: string, cor: Color3): TextButton
	local b = Instance.new("TextButton")
	b.BackgroundColor3 = cor
	b.Font = Enum.Font.FredokaOne
	b.TextSize = 15
	b.TextWrapped = true
	b.TextColor3 = Color3.new(1, 1, 1)
	b.Text = txt
	b.Parent = pai
	cantos(b)
	return b
end

local abrir = botao(gui, T("🛒 LOJA", "🛒 SHOP"), Color3.fromRGB(255, 87, 34))
abrir.AnchorPoint = Vector2.new(0, 1)
abrir.Position = UDim2.new(0, 190, 1, -16)
abrir.Size = UDim2.fromOffset(110, 48)
abrir.TextSize = 18

local janela = Instance.new("ScrollingFrame")
janela.AnchorPoint = Vector2.new(0.5, 0.5)
janela.Position = UDim2.fromScale(0.5, 0.5)
janela.Size = UDim2.new(0, 420, 0.75, 0)
janela.BackgroundColor3 = Color3.fromRGB(24, 26, 36)
janela.AutomaticCanvasSize = Enum.AutomaticSize.Y
janela.CanvasSize = UDim2.new()
janela.ScrollBarThickness = 6
janela.Visible = false
janela.Parent = gui
cantos(janela)
local lista = Instance.new("UIListLayout")
lista.Padding = UDim.new(0, 8)
lista.HorizontalAlignment = Enum.HorizontalAlignment.Center
lista.Parent = janela
local pad = Instance.new("UIPadding")
pad.PaddingTop, pad.PaddingBottom = UDim.new(0, 10), UDim.new(0, 10)
pad.Parent = janela

local function linha(txt: string, cor: Color3, preco: (TextButton) -> (), acao: () -> ())
	local b = botao(janela, txt, cor)
	b.Size = UDim2.new(1, -20, 0, 52)
	task.spawn(preco, b)
	b.Activated:Connect(acao)
end

local temAlgo = false
for _, p in PRODUTOS do
	local id = Cfg.Produtos[p[1]]
	if id and id ~= 0 then
		temAlgo = true
		linha(p[2], p[3], function(b)
			local ok, info = pcall(MPS.GetProductInfo, MPS, id, Enum.InfoType.Product)
			if ok and info and info.PriceInRobux then
				b.Text = p[2] .. "   ⏣ " .. info.PriceInRobux
			end
		end, function()
			MPS:PromptProductPurchase(plr, id)
		end)
	end
end
for _, p in PASSES do
	local id = Cfg.Passes[p[1]]
	if id and id ~= 0 then
		temAlgo = true
		linha(p[2], p[3], function(b)
			local ok, info = pcall(MPS.GetProductInfo, MPS, id, Enum.InfoType.GamePass)
			if ok and info and info.PriceInRobux then
				b.Text = p[2] .. "   ⏣ " .. info.PriceInRobux
			end
		end, function()
			MPS:PromptGamePassPurchase(plr, id)
		end)
	end
end

-- presente: escolher o amigo e depois comprar
local idPresente = Cfg.Produtos.Presente
if idPresente and idPresente ~= 0 then
	temAlgo = true
	local titulo = Instance.new("TextLabel")
	titulo.Size = UDim2.new(1, -20, 0, 26)
	titulo.BackgroundTransparency = 1
	titulo.Font = Enum.Font.FredokaOne
	titulo.TextSize = 17
	titulo.TextColor3 = Color3.fromRGB(255, 221, 87)
	titulo.Text = T("🎀 Dar presente (90 min de renda) para:", "🎀 Gift (90 min of income) to:")
	titulo.Parent = janela
	local amigos = Instance.new("Frame")
	amigos.Size = UDim2.new(1, -20, 0, 0)
	amigos.AutomaticSize = Enum.AutomaticSize.Y
	amigos.BackgroundTransparency = 1
	amigos.Parent = janela
	local la = Instance.new("UIListLayout")
	la.Padding = UDim.new(0, 6)
	la.Parent = amigos
	local function montar()
		for _, c in amigos:GetChildren() do
			if c:IsA("TextButton") then
				c:Destroy()
			end
		end
		for _, o in Players:GetPlayers() do
			if o ~= plr then
				local b = botao(amigos, "🎁 " .. o.DisplayName, Color3.fromRGB(233, 30, 99))
				b.Size = UDim2.new(1, 0, 0, 40)
				b.Activated:Connect(function()
					PresenteAlvo:FireServer(o.UserId)
					MPS:PromptProductPurchase(plr, idPresente)
				end)
			end
		end
	end
	Players.PlayerAdded:Connect(montar)
	Players.PlayerRemoving:Connect(function()
		task.defer(montar)
	end)
	montar()
end

abrir.Visible = temAlgo
abrir.Activated:Connect(function()
	janela.Visible = not janela.Visible
end)

-- oferta de entrada aparece sozinha para quem acabou de chegar
local idInicial = Cfg.Produtos.Inicial
if idInicial and idInicial ~= 0 then
	task.delay(90, function()
		MPS:PromptProductPurchase(plr, idInicial)
	end)
end

local faixa = Instance.new("TextLabel")
faixa.AnchorPoint = Vector2.new(0.5, 0)
faixa.Position = UDim2.new(0.5, 0, 0, 160)
faixa.Size = UDim2.fromOffset(440, 34)
faixa.BackgroundColor3 = Color3.fromRGB(156, 39, 176)
faixa.Font = Enum.Font.FredokaOne
faixa.TextSize = 17
faixa.TextColor3 = Color3.new(1, 1, 1)
faixa.Visible = false
faixa.Parent = gui
cantos(faixa)
Aviso.OnClientEvent:Connect(function(tipo: string, nome: string)
	faixa.Text = if tipo == "servidor"
		then T(
			nome .. " ligou x2 para TODO MUNDO por 10 minutos! 🌟",
			nome .. " turned on x2 for EVERYONE for 10 minutes! 🌟"
		)
		elseif tipo == "recebeu" then T(nome .. " te deu um presente! 🎁", nome .. " sent you a gift! 🎁")
		else T("Presente entregue para " .. nome .. "! 🎁", "Gift delivered to " .. nome .. "! 🎁")
	faixa.Visible = true
	task.delay(6, function()
		faixa.Visible = false
	end)
end)

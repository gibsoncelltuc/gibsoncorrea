--!strict
-- Botão LOJA e janela de compras (jogos fora do motor). Só mostra o que tiver id preenchido no Loja.server.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local MPS = game:GetService("MarketplaceService")

local plr = Players.LocalPlayer
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"
local function T(a: string, b: string): string
	return if PT then a else b
end
local cfg = RS:WaitForChild("LojaConfig", 10) :: StringValue?
if not cfg then
	return
end
local ids: { [string]: number } = {}
for k, v in string.gmatch(cfg.Value, "(%w+)=(%d+)") do
	ids[k] = tonumber(v) :: number
end
local PresenteAlvo = RS:WaitForChild("PresenteAlvo") :: RemoteEvent
local Aviso = RS:WaitForChild("AvisoLoja") :: RemoteEvent

local ITENS = {
	{
		"Inicial",
		T("🎁 OFERTA DE ENTRADA: moedas + turbo", "🎁 STARTER OFFER: coins + turbo"),
		Color3.fromRGB(255, 87, 34),
		"produto",
	},
	{
		"Turbo",
		T("⚡ Turbo x2 por 10 minutos", "⚡ x2 Turbo for 10 minutes"),
		Color3.fromRGB(3, 169, 244),
		"produto",
	},
	{
		"BoostServidor",
		T("🌟 x2 para o SERVIDOR TODO (10 min)", "🌟 x2 for the WHOLE SERVER (10 min)"),
		Color3.fromRGB(156, 39, 176),
		"produto",
	},
	{ "Moedas1", T("Pacote pequeno de moedas", "Small coin pack"), Color3.fromRGB(76, 175, 80), "produto" },
	{ "Moedas2", T("Pacote médio de moedas", "Medium coin pack"), Color3.fromRGB(56, 142, 60), "produto" },
	{ "Moedas3", T("Pacote grande de moedas", "Big coin pack"), Color3.fromRGB(27, 94, 32), "produto" },
	{ "VIP", T("👑 VIP: +50% para sempre", "👑 VIP: +50% forever"), Color3.fromRGB(255, 193, 7), "passe" },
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

local tem = false
for _, it in ITENS do
	local id = ids[it[1]]
	if id and id ~= 0 then
		tem = true
		local b = botao(janela, it[2], it[3])
		b.Size = UDim2.new(1, -20, 0, 52)
		task.spawn(function()
			local ok, info = pcall(
				MPS.GetProductInfo,
				MPS,
				id,
				if it[4] == "passe" then Enum.InfoType.GamePass else Enum.InfoType.Product
			)
			if ok and info and info.PriceInRobux then
				b.Text = it[2] .. "   ⏣ " .. info.PriceInRobux
			end
		end)
		b.Activated:Connect(function()
			if it[4] == "passe" then
				MPS:PromptGamePassPurchase(plr, id)
			else
				MPS:PromptProductPurchase(plr, id)
			end
		end)
	end
end
local idPresente = ids.Presente
if idPresente and idPresente ~= 0 then
	tem = true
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
				local b = botao(
					amigos,
					T("🎁 Dar presente para ", "🎁 Gift to ") .. o.DisplayName,
					Color3.fromRGB(233, 30, 99)
				)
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
abrir.Visible = tem
abrir.Activated:Connect(function()
	janela.Visible = not janela.Visible
end)
if ids.Inicial and ids.Inicial ~= 0 then
	task.delay(90, function()
		MPS:PromptProductPurchase(plr, ids.Inicial)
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

--!strict
-- Botão "LOJA DE VISUAL": vitrine com foto, nome e preço; PROVAR veste na hora, COMPRAR abre a compra do Roblox.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local MPS = game:GetService("MarketplaceService")

local plr = Players.LocalPlayer
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"
local lista = RS:WaitForChild("LojaAvatarItens", 10) :: StringValue?
local Provar = RS:WaitForChild("Provador", 10) :: RemoteEvent?
if not lista or not Provar or lista.Value == "" then
	return
end
local ids = {}
for s in string.gmatch(lista.Value, "%d+") do
	table.insert(ids, tonumber(s) :: number)
end

local gui = Instance.new("ScreenGui")
gui.Name = "LojaAvatar"
gui.ResetOnSpawn = false
gui.DisplayOrder = 6
gui.Parent = plr:WaitForChild("PlayerGui")

local function cantos(o: Instance, r: number)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, r)
	c.Parent = o
end
local function botao(pai: Instance, txt: string, cor: Color3): TextButton
	local b = Instance.new("TextButton")
	b.BackgroundColor3 = cor
	b.Font = Enum.Font.FredokaOne
	b.TextSize = 14
	b.TextColor3 = Color3.new(1, 1, 1)
	b.Text = txt
	b.Parent = pai
	cantos(b, 10)
	return b
end

local abrir = botao(gui, if PT then "👕 LOJA DE VISUAL" else "👕 AVATAR SHOP", Color3.fromRGB(156, 39, 176))
abrir.AnchorPoint = Vector2.new(0, 1)
abrir.Position = UDim2.new(0, 12, 1, -16)
abrir.Size = UDim2.fromOffset(170, 48)
abrir.TextSize = 16

local janela = Instance.new("Frame")
janela.AnchorPoint = Vector2.new(0.5, 0.5)
janela.Position = UDim2.fromScale(0.5, 0.5)
janela.Size = UDim2.new(0.7, 0, 0.7, 0)
janela.BackgroundColor3 = Color3.fromRGB(24, 26, 36)
janela.Visible = false
janela.Parent = gui
cantos(janela, 18)
local titulo = Instance.new("TextLabel")
titulo.Size = UDim2.new(1, -120, 0, 40)
titulo.Position = UDim2.fromOffset(16, 6)
titulo.BackgroundTransparency = 1
titulo.Font = Enum.Font.FredokaOne
titulo.TextSize = 22
titulo.TextXAlignment = Enum.TextXAlignment.Left
titulo.TextColor3 = Color3.new(1, 1, 1)
titulo.Text = if PT then "Prove antes de comprar" else "Try before you buy"
titulo.Parent = janela
local fechar = botao(janela, "X", Color3.fromRGB(244, 67, 54))
fechar.Size = UDim2.fromOffset(36, 36)
fechar.Position = UDim2.new(1, -46, 0, 8)
local tirar = botao(janela, if PT then "TIRAR TUDO" else "REMOVE ALL", Color3.fromRGB(96, 104, 122))
tirar.Size = UDim2.fromOffset(110, 36)
tirar.Position = UDim2.new(1, -164, 0, 8)

local grade = Instance.new("ScrollingFrame")
grade.Position = UDim2.fromOffset(12, 54)
grade.Size = UDim2.new(1, -24, 1, -66)
grade.BackgroundTransparency = 1
grade.ScrollBarThickness = 6
grade.AutomaticCanvasSize = Enum.AutomaticSize.Y
grade.CanvasSize = UDim2.new()
grade.Parent = janela
local layout = Instance.new("UIGridLayout")
layout.CellSize = UDim2.fromOffset(150, 220)
layout.CellPadding = UDim2.fromOffset(10, 10)
layout.Parent = grade

for _, id in ids do
	local card = Instance.new("Frame")
	card.BackgroundColor3 = Color3.fromRGB(40, 44, 60)
	card.Parent = grade
	cantos(card, 12)
	local foto = Instance.new("ImageLabel")
	foto.Size = UDim2.fromOffset(110, 110)
	foto.Position = UDim2.fromOffset(20, 8)
	foto.BackgroundTransparency = 1
	foto.Image = "rbxthumb://type=Asset&id=" .. id .. "&w=150&h=150"
	foto.Parent = card
	local nome = Instance.new("TextLabel")
	nome.Size = UDim2.new(1, -12, 0, 34)
	nome.Position = UDim2.fromOffset(6, 120)
	nome.BackgroundTransparency = 1
	nome.Font = Enum.Font.GothamMedium
	nome.TextSize = 12
	nome.TextWrapped = true
	nome.TextColor3 = Color3.new(1, 1, 1)
	nome.Text = "..."
	nome.Parent = card
	local provar = botao(card, if PT then "PROVAR" else "TRY ON", Color3.fromRGB(0, 150, 136))
	provar.Size = UDim2.new(1, -16, 0, 26)
	provar.Position = UDim2.fromOffset(8, 156)
	local comprar = botao(card, "...", Color3.fromRGB(76, 175, 80))
	comprar.Size = UDim2.new(1, -16, 0, 26)
	comprar.Position = UDim2.fromOffset(8, 188)
	task.spawn(function()
		local ok, info = pcall(MPS.GetProductInfo, MPS, id, Enum.InfoType.Asset)
		if ok and info then
			nome.Text = info.Name
			comprar.Text = if info.IsForSale and info.PriceInRobux
				then "⏣ " .. info.PriceInRobux
				else (if PT then "indisponível" else "off sale")
		end
	end)
	provar.Activated:Connect(function()
		(Provar :: RemoteEvent):FireServer(id)
	end)
	comprar.Activated:Connect(function()
		MPS:PromptPurchase(plr, id)
	end)
end

abrir.Activated:Connect(function()
	janela.Visible = not janela.Visible
end)
fechar.Activated:Connect(function()
	janela.Visible = false
end)
tirar.Activated:Connect(function()
	(Provar :: RemoteEvent):FireServer("tirar")
end)

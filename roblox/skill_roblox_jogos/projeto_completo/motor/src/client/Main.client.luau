--!strict
-- Interface feita em código: barra de moedas, loja, alimentar, renascer e fala do bicho. Inglês e português.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local MPS = game:GetService("MarketplaceService")

local plr = Players.LocalPlayer
local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local Acao = RS:WaitForChild("Acao") :: RemoteFunction
local Estado = RS:WaitForChild("Estado") :: RemoteEvent
local Fala = RS:WaitForChild("Fala") :: RemoteEvent

local PT = string.sub(plr.LocaleId, 1, 2) == "pt"
local function L(t): string
	return if PT then t.pt else t.en
end
local TXT = {
	porSeg = if PT then "/s" else "/s",
	comprar = if PT then "Comprar" else "Buy",
	tem = if PT then "Tem" else "Owned",
	dobro = if PT then "RENDA EM DOBRO" else "DOUBLE INCOME",
	loja = if PT then "Loja" else "Shop",
}

local function curto(n: number): string
	local s = { "", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc", "Ud", "Dd", "Td", "Qad", "Qid" }
	local i = 1
	while n >= 1000 and i < #s do
		n /= 1000
		i += 1
	end
	return if i == 1 then tostring(math.floor(n)) else string.format("%.2f%s", n, s[i])
end

local gui = Instance.new("ScreenGui")
gui.Name = "Jogo"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = false
gui.Parent = plr:WaitForChild("PlayerGui")

local function cantos(o: Instance, r: number)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, r)
	c.Parent = o
end

local function rotulo(pai: Instance, txt: string, tam: number): TextLabel
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.FredokaOne
	t.TextSize = tam
	t.TextColor3 = Color3.new(1, 1, 1)
	t.TextStrokeTransparency = 0.5
	t.Text = txt
	t.Parent = pai
	return t
end

local function botao(pai: Instance, txt: string, cor: Color3): TextButton
	local b = Instance.new("TextButton")
	b.AutoButtonColor = true
	b.BackgroundColor3 = cor
	b.Font = Enum.Font.FredokaOne
	b.TextSize = 20
	b.TextColor3 = Color3.new(1, 1, 1)
	b.Text = txt
	b.Parent = pai
	cantos(b, 12)
	local s = Instance.new("UIStroke")
	s.Thickness = 2
	s.Color = cor:Lerp(Color3.new(0, 0, 0), 0.35)
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	s.Parent = b
	return b
end

-- barra de cima
local topo = Instance.new("Frame")
topo.AnchorPoint = Vector2.new(0.5, 0)
topo.Position = UDim2.new(0.5, 0, 0, 8)
topo.Size = UDim2.fromOffset(300, 64)
topo.BackgroundColor3 = Color3.fromRGB(28, 32, 44)
topo.BackgroundTransparency = 0.15
topo.Parent = gui
cantos(topo, 16)
local moedas = rotulo(topo, "0", 30)
moedas.Size = UDim2.new(1, 0, 0, 36)
moedas.TextColor3 = Color3.fromRGB(255, 221, 87)
local renda = rotulo(topo, "", 16)
renda.Position = UDim2.fromOffset(0, 36)
renda.Size = UDim2.new(1, 0, 0, 22)

-- loja (lado esquerdo; em telas pequenas ocupa menos)
local loja = Instance.new("ScrollingFrame")
loja.Position = UDim2.new(0, 8, 0.5, 0)
loja.AnchorPoint = Vector2.new(0, 0.5)
loja.Size = UDim2.new(0, 250, 0.62, 0)
loja.BackgroundColor3 = Color3.fromRGB(28, 32, 44)
loja.BackgroundTransparency = 0.15
loja.ScrollBarThickness = 6
loja.AutomaticCanvasSize = Enum.AutomaticSize.Y
loja.CanvasSize = UDim2.new()
loja.Parent = gui
cantos(loja, 16)
local lista = Instance.new("UIListLayout")
lista.Padding = UDim.new(0, 6)
lista.HorizontalAlignment = Enum.HorizontalAlignment.Center
lista.Parent = loja
local pad = Instance.new("UIPadding")
pad.PaddingTop = UDim.new(0, 8)
pad.PaddingBottom = UDim.new(0, 8)
pad.Parent = loja

local linhas: { [string]: { btn: TextButton, qtd: TextLabel, it: any } } = {}
for _, it in Cfg.Itens do
	local f = Instance.new("Frame")
	f.Size = UDim2.new(1, -16, 0, 62)
	f.BackgroundColor3 = Color3.fromRGB(44, 50, 68)
	f.Parent = loja
	cantos(f, 12)
	local bola = Instance.new("Frame")
	bola.Size = UDim2.fromOffset(40, 40)
	bola.Position = UDim2.fromOffset(8, 11)
	bola.BackgroundColor3 = it.cor
	bola.Parent = f
	cantos(bola, 20)
	local nome = rotulo(f, L(it), 16)
	nome.Position = UDim2.fromOffset(56, 4)
	nome.Size = UDim2.new(1, -60, 0, 20)
	nome.TextXAlignment = Enum.TextXAlignment.Left
	local qtd = rotulo(f, "", 13)
	qtd.Position = UDim2.fromOffset(56, 24)
	qtd.Size = UDim2.new(0, 80, 0, 16)
	qtd.TextXAlignment = Enum.TextXAlignment.Left
	qtd.TextColor3 = Color3.fromRGB(190, 200, 220)
	local b = botao(f, "", Color3.fromRGB(76, 175, 80))
	b.TextSize = 15
	b.Size = UDim2.fromOffset(96, 26)
	b.Position = UDim2.new(1, -104, 1, -32)
	b.Activated:Connect(function()
		Acao:InvokeServer("comprar", it.id)
	end)
	linhas[it.id] = { btn = b, qtd = qtd, it = it }
end

-- botões de baixo
local alimentar = botao(gui, L(Cfg.Acao), Color3.fromRGB(255, 152, 0))
alimentar.AnchorPoint = Vector2.new(0.5, 1)
alimentar.Position = UDim2.new(0.5, 0, 1, -16)
alimentar.Size = UDim2.fromOffset(250, 56)
alimentar.TextSize = 22
local renascer = botao(gui, "", Color3.fromRGB(156, 39, 176))
renascer.AnchorPoint = Vector2.new(1, 1)
renascer.Position = UDim2.new(1, -12, 1, -16)
renascer.Size = UDim2.fromOffset(210, 56)
renascer.TextSize = 16
renascer.TextWrapped = true

-- balão de fala
local balao = rotulo(gui, "", 24)
balao.AnchorPoint = Vector2.new(0.5, 0)
balao.Position = UDim2.new(0.5, 0, 0, 84)
balao.Size = UDim2.fromOffset(420, 44)
balao.BackgroundTransparency = 1
balao.TextTransparency = 1

alimentar.Activated:Connect(function()
	Acao:InvokeServer("alimentar")
end)
renascer.Activated:Connect(function()
	Acao:InvokeServer("renascer")
end)

-- compra em Robux quando os ids estiverem preenchidos na configuração
local function pedirProduto(id: number)
	if id ~= 0 then
		MPS:PromptProductPurchase(plr, id)
	end
end
moedas.InputBegan:Connect(function(i)
	if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then
		pedirProduto(Cfg.Produtos.Moedas1)
	end
end)

Fala.OnClientEvent:Connect(function(txt: string)
	balao.Text = "“" .. txt .. "”"
	balao.TextTransparency = 0
	balao.TextStrokeTransparency = 0.4
	task.delay(2.2, function()
		TweenService:Create(balao, TweenInfo.new(0.6), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
	end)
end)

task.spawn(function()
	local aviso = RS:WaitForChild("AvisoReliquia", 30) :: RemoteEvent?
	if aviso then
		aviso.OnClientEvent:Connect(function(txt: string)
			balao.Text = txt
			balao.TextTransparency = 0
			balao.TextStrokeTransparency = 0.4
			task.delay(2.5, function()
				TweenService:Create(balao, TweenInfo.new(0.6), { TextTransparency = 1, TextStrokeTransparency = 1 })
					:Play()
			end)
		end)
	end
end)

Estado.OnClientEvent:Connect(function(e)
	moedas.Text = curto(e.moedas) .. " " .. L(Cfg.Moeda)
	renda.Text = "+"
		.. curto(e.renda)
		.. TXT.porSeg
		.. (if e.boost > 0 then "  •  " .. TXT.dobro .. " " .. e.boost .. "s" else "")
	renda.TextColor3 = if e.boost > 0 then Color3.fromRGB(255, 183, 77) else Color3.new(1, 1, 1)
	for id, l in linhas do
		local tenho = e.itens[id] or 0
		local custo = math.floor(l.it.custo * 1.15 ^ tenho)
		l.qtd.Text = "x2 @"
			.. ((tenho // 25 + 1) * 25)
			.. "  "
			.. TXT.tem
			.. ": "
			.. tenho
			.. "  (+"
			.. curto(l.it.renda)
			.. TXT.porSeg
			.. ")"
		l.btn.Text = curto(custo)
		l.btn.BackgroundColor3 = if e.moedas >= custo then Color3.fromRGB(76, 175, 80) else Color3.fromRGB(96, 104, 122)
	end
	alimentar.BackgroundColor3 = if e.boost > 0 then Color3.fromRGB(96, 104, 122) else Color3.fromRGB(255, 152, 0)
	renascer.Text = L(Cfg.Renascer) .. "\n" .. curto(e.custoRenascer)
	renascer.BackgroundColor3 = if e.moedas >= e.custoRenascer
		then Color3.fromRGB(156, 39, 176)
		else Color3.fromRGB(96, 104, 122)
end)

Acao:InvokeServer("estado")

--!strict
-- Painel do pet (fome, alegria, nível), botões de cuidar e lista de adoção. Inglês e português.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")

local plr = Players.LocalPlayer
local Pedido = RS:WaitForChild("Pedido") :: RemoteFunction
local Estado = RS:WaitForChild("Estado") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local LISTA = {
	{ id = "boto", nome = if PT then "Botinho" else "Baby Boto", custo = 0 },
	{ id = "curupira", nome = if PT then "Curupirinha" else "Little Curupira", custo = 300 },
	{ id = "dragao", nome = if PT then "Dragãozinho" else "Tiny Dragon", custo = 2500 },
	{ id = "kitsune", nome = if PT then "Kitsune Bebê" else "Kitsune Kit", custo = 20000 },
	{ id = "fenix", nome = if PT then "Fênix Filhote" else "Phoenix Chick", custo = 150000 },
}
local NOME = {}
for _, l in LISTA do
	NOME[l.id] = l.nome
end

local gui = Instance.new("ScreenGui")
gui.Name = "Lendas"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")

local function caixa(classe: string, ancora: Vector2, pos: UDim2, tam: UDim2, cor: Color3, txt: string): any
	local o = Instance.new(classe) :: any
	o.AnchorPoint, o.Position, o.Size = ancora, pos, tam
	o.BackgroundColor3 = cor
	o.Font = Enum.Font.FredokaOne
	o.TextSize = 17
	o.TextWrapped = true
	o.TextColor3 = Color3.new(1, 1, 1)
	o.Text = txt
	o.Parent = gui
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 14)
	c.Parent = o
	return o
end

local info = caixa(
	"TextLabel",
	Vector2.new(0.5, 0),
	UDim2.new(0.5, 0, 0, 8),
	UDim2.fromOffset(400, 64),
	Color3.fromRGB(28, 32, 44),
	""
)
local comer = caixa(
	"TextButton",
	Vector2.new(1, 1),
	UDim2.new(1, -16, 1, -90),
	UDim2.fromOffset(140, 70),
	Color3.fromRGB(255, 152, 0),
	if PT then "ALIMENTAR" else "FEED"
)
local brincar = caixa(
	"TextButton",
	Vector2.new(1, 1),
	UDim2.new(1, -164, 1, -90),
	UDim2.fromOffset(140, 70),
	Color3.fromRGB(233, 30, 99),
	if PT then "BRINCAR" else "PLAY"
)
comer.Activated:Connect(function()
	Pedido:InvokeServer("alimentar")
end)
brincar.Activated:Connect(function()
	Pedido:InvokeServer("brincar")
end)

local botoes = {}
for i, l in LISTA do
	local b = caixa(
		"TextButton",
		Vector2.new(0, 0.5),
		UDim2.new(0, 10, 0.5, (i - 3) * 52),
		UDim2.fromOffset(200, 46),
		Color3.fromRGB(76, 175, 80),
		""
	)
	b.TextSize = 15
	b.Activated:Connect(function()
		Pedido:InvokeServer("adotar", l.id)
	end)
	botoes[i] = b
end

Estado.OnClientEvent:Connect(function(e)
	local p = e.pets[e.ativo]
	if p then
		info.Text = NOME[p.id]
			.. "  •  "
			.. (if PT then "Nível " else "Level ")
			.. p.nivel
			.. " ("
			.. p.fase
			.. ")\n"
			.. (if PT then "Fome " else "Food ")
			.. math.floor(p.fome)
			.. "%   "
			.. (if PT then "Alegria " else "Joy ")
			.. math.floor(p.alegria)
			.. "%   •   "
			.. e.moedas
	else
		info.Text = (if PT then "Adote seu primeiro filhote de lenda!" else "Adopt your first baby legend!")
			.. "\n"
			.. e.moedas
	end
	for i, l in LISTA do
		botoes[i].Text = (if PT then "Adotar " else "Adopt ")
			.. l.nome
			.. "\n"
			.. (if l.custo == 0 then (if PT then "grátis" else "free") else tostring(l.custo))
		botoes[i].BackgroundColor3 = if e.moedas >= l.custo
			then Color3.fromRGB(76, 175, 80)
			else Color3.fromRGB(96, 104, 122)
	end
end)

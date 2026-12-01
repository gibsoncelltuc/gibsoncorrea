--!strict
-- Botões do talento sem limite e do cruzamento (canto direito, abaixo das missões).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")

local plr = Players.LocalPlayer
local Pedido = RS:WaitForChild("Extras") :: RemoteFunction
local Aviso = RS:WaitForChild("ExtrasEstado") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local gui = Instance.new("ScreenGui")
gui.Name = "Extras"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")

local function botao(y: number, cor: Color3): TextButton
	local b = Instance.new("TextButton")
	b.AnchorPoint = Vector2.new(1, 0)
	b.Position = UDim2.new(1, -12, 0, y)
	b.Size = UDim2.fromOffset(220, 50)
	b.BackgroundColor3 = cor
	b.Font = Enum.Font.FredokaOne
	b.TextSize = 15
	b.TextWrapped = true
	b.TextColor3 = Color3.new(1, 1, 1)
	b.Parent = gui
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 12)
	c.Parent = b
	return b
end

local talento = botao(192, Color3.fromRGB(0, 150, 136))
local cruzar = botao(248, Color3.fromRGB(233, 30, 99))
talento.Activated:Connect(function()
	Pedido:InvokeServer("talento")
end)
cruzar.Activated:Connect(function()
	Pedido:InvokeServer("cruzar")
end)

local function curto(n: number): string
	local s = { "", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc" }
	local i = 1
	while n >= 1000 and i < #s do
		n /= 1000
		i += 1
	end
	return if i == 1 then tostring(math.floor(n)) else string.format("%.1f%s", n, s[i])
end

Aviso.OnClientEvent:Connect(function(e)
	talento.Text = (if PT then "Instinto nível " else "Instinct level ") .. e.talento .. "  (+25%)\n" .. curto(e.custo)
	if e.espera > 0 then
		cruzar.Text = (if PT then "Filhote em " else "Cub in ")
			.. math.ceil(e.espera / 60)
			.. " min  •  "
			.. e.filhotes
		cruzar.BackgroundColor3 = Color3.fromRGB(96, 104, 122)
	else
		cruzar.Text = (if PT then "CRUZAR: filhote único!" else "BREED: unique cub!") .. "  •  " .. e.filhotes
		cruzar.BackgroundColor3 = Color3.fromRGB(233, 30, 99)
	end
end)
local doDia = Instance.new("TextLabel")
doDia.AnchorPoint = Vector2.new(0.5, 0)
doDia.Position = UDim2.new(0.5, 0, 0, 132)
doDia.Size = UDim2.fromOffset(360, 24)
doDia.BackgroundTransparency = 1
doDia.Font = Enum.Font.FredokaOne
doDia.TextSize = 16
doDia.TextColor3 = Color3.fromRGB(129, 212, 250)
doDia.TextStrokeTransparency = 0.4
doDia.Parent = gui
local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local function mostrarDoDia()
	local id = workspace:GetAttribute("ItemDoDia")
	for _, it in Cfg.Itens do
		if it.id == id then
			doDia.Text = (if PT then "Destaque de hoje (x3): " .. it.pt else "Today's pick (x3): " .. it.en)
		end
	end
end
workspace:GetAttributeChangedSignal("ItemDoDia"):Connect(mostrarDoDia)
mostrarDoDia()

Pedido:InvokeServer("estado")
task.spawn(function()
	while task.wait(30) do
		Pedido:InvokeServer("estado")
	end
end)

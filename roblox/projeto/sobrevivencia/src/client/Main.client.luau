--!strict
-- Barras de fome, sede e experiência, e o botão de comer/beber (toque, clique ou tecla E). Inglês e português.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")

local plr = Players.LocalPlayer
local Estado = RS:WaitForChild("Estado") :: RemoteEvent
local Usar = RS:WaitForChild("Usar") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local gui = Instance.new("ScreenGui")
gui.Name = "Sobrevivencia"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")

local function barra(i: number, nome: string, cor: Color3): (Frame, TextLabel)
	local fundo = Instance.new("Frame")
	fundo.Position = UDim2.fromOffset(12, 60 + i * 30)
	fundo.Size = UDim2.fromOffset(220, 22)
	fundo.BackgroundColor3 = Color3.fromRGB(28, 32, 44)
	fundo.Parent = gui
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 8)
	c.Parent = fundo
	local cheio = Instance.new("Frame")
	cheio.Size = UDim2.fromScale(1, 1)
	cheio.BackgroundColor3 = cor
	cheio.Parent = fundo
	local c2 = c:Clone()
	c2.Parent = cheio
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.FredokaOne
	t.TextSize = 14
	t.TextColor3 = Color3.new(1, 1, 1)
	t.Text = nome
	t.ZIndex = 2
	t.Parent = fundo
	return cheio, t
end

local fome = barra(0, if PT then "Fome" else "Hunger", Color3.fromRGB(239, 108, 0))
local sede = barra(1, if PT then "Sede" else "Thirst", Color3.fromRGB(33, 150, 243))
local xp, xpTxt = barra(2, "XP", Color3.fromRGB(124, 179, 66))

local usar = Instance.new("TextButton")
usar.AnchorPoint = Vector2.new(1, 1)
usar.Position = UDim2.new(1, -16, 1, -90)
usar.Size = UDim2.fromOffset(150, 110)
usar.BackgroundColor3 = Color3.fromRGB(76, 175, 80)
usar.Font = Enum.Font.FredokaOne
usar.TextSize = 20
usar.TextWrapped = true
usar.TextColor3 = Color3.new(1, 1, 1)
usar.Text = if PT then "COMER / BEBER" else "EAT / DRINK"
usar.Parent = gui
local cu = Instance.new("UICorner")
cu.CornerRadius = UDim.new(0, 16)
cu.Parent = usar

local function agir()
	Usar:FireServer()
end
usar.Activated:Connect(agir)
UIS.InputBegan:Connect(function(i, processado)
	if not processado and i.KeyCode == Enum.KeyCode.E then
		agir()
	end
end)

Estado.OnClientEvent:Connect(function(e)
	fome.Size = UDim2.fromScale(e.fome / 100, 1)
	sede.Size = UDim2.fromScale(e.sede / 100, 1)
	xp.Size = UDim2.fromScale(math.clamp(e.xp / e.prox, 0, 1), 1)
	xpTxt.Text = (if PT then "Nível " else "Level ") .. e.nivel
end)

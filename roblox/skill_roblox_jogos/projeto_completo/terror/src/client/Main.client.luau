--!strict
-- Faixa da noite e da lenda, barra de lenha e botão de pegar/entregar (toque, clique ou tecla E).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")

local plr = Players.LocalPlayer
local Estado = RS:WaitForChild("Estado") :: RemoteEvent
local Pegar = RS:WaitForChild("Pegar") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local gui = Instance.new("ScreenGui")
gui.Name = "Lendas"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")

local function rotulo(y: number, tam: number, alt: number): TextLabel
	local t = Instance.new("TextLabel")
	t.AnchorPoint = Vector2.new(0.5, 0)
	t.Position = UDim2.new(0.5, 0, 0, y)
	t.Size = UDim2.fromOffset(460, alt)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.Creepster
	t.TextSize = tam
	t.TextColor3 = Color3.new(1, 1, 1)
	t.TextStrokeTransparency = 0.3
	t.Text = ""
	t.Parent = gui
	return t
end
local titulo = rotulo(8, 34, 40)
local dica = rotulo(48, 18, 24)
dica.Font = Enum.Font.GothamMedium
local lenha = rotulo(76, 18, 24)
lenha.Font = Enum.Font.GothamBold
lenha.TextColor3 = Color3.fromRGB(255, 183, 77)

local b = Instance.new("TextButton")
b.AnchorPoint = Vector2.new(1, 1)
b.Position = UDim2.new(1, -16, 1, -90)
b.Size = UDim2.fromOffset(160, 110)
b.BackgroundColor3 = Color3.fromRGB(121, 85, 72)
b.Font = Enum.Font.FredokaOne
b.TextSize = 19
b.TextWrapped = true
b.TextColor3 = Color3.new(1, 1, 1)
b.Parent = gui
local c = Instance.new("UICorner")
c.CornerRadius = UDim.new(0, 16)
c.Parent = b

local function agir()
	Pegar:FireServer()
end
b.Activated:Connect(agir)
UIS.InputBegan:Connect(function(i, processado)
	if not processado and i.KeyCode == Enum.KeyCode.E then
		agir()
	end
end)

Estado.OnClientEvent:Connect(function(e)
	local nome = if PT then e.lenda.pt else e.lenda.en
	if e.fase == "noite" then
		titulo.Text = (if PT then "NOITE " else "NIGHT ")
			.. e.noite
			.. ": "
			.. nome
			.. "  "
			.. math.ceil(e.resta)
			.. "s"
		titulo.TextColor3 = Color3.fromRGB(255, 82, 82)
		dica.Text = if PT then e.lenda.dica.pt else e.lenda.dica.en
	else
		titulo.Text = (if PT then "DIA: junte lenha  " else "DAY: gather firewood  ") .. math.ceil(e.resta) .. "s"
		titulo.TextColor3 = Color3.fromRGB(255, 241, 118)
		dica.Text = (if PT then "Esta noite vem: " else "Tonight: ") .. nome
	end
	lenha.Text = (if PT then "Fogueira " else "Campfire ")
		.. string.format("%.0f", e.lenha)
		.. "/15   •   "
		.. (if PT then "Nas mãos " else "Carrying ")
		.. e.carga
		.. "/3"
	b.Text = if e.carga > 0
		then (if PT then "ENTREGAR / PEGAR LENHA" else "DROP / GRAB FIREWOOD")
		else (if PT then "PEGAR LENHA" else "GRAB FIREWOOD")
end)

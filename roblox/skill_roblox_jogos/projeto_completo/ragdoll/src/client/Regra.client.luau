--!strict
-- Faixa no alto da tela com a regra atual da arena.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")

local plr = Players.LocalPlayer
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"
local gui = Instance.new("ScreenGui")
gui.Name = "Regra"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")
local t = Instance.new("TextLabel")
t.AnchorPoint = Vector2.new(0.5, 0)
t.Position = UDim2.new(0.5, 0, 0, 58)
t.Size = UDim2.fromOffset(320, 30)
t.BackgroundTransparency = 1
t.Font = Enum.Font.FredokaOne
t.TextSize = 20
t.TextColor3 = Color3.fromRGB(129, 212, 250)
t.TextStrokeTransparency = 0.4
t.Text = ""
t.Parent = gui

RS:WaitForChild("Regra").OnClientEvent:Connect(function(r)
	t.Text = if PT then r.pt else r.en
end)

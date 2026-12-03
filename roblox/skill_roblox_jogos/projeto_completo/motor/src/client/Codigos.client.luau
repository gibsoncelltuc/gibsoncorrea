--!strict
-- Caixa para digitar código de resgate e botão do passe VIP (canto direito, abaixo dos outros).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local MPS = game:GetService("MarketplaceService")

local plr = Players.LocalPlayer
local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local Resgatar = RS:WaitForChild("Resgatar") :: RemoteFunction
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local gui = Instance.new("ScreenGui")
gui.Name = "Codigos"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")

local caixa = Instance.new("TextBox")
caixa.AnchorPoint = Vector2.new(1, 0)
caixa.Position = UDim2.new(1, -12, 0, 304)
caixa.Size = UDim2.fromOffset(220, 36)
caixa.BackgroundColor3 = Color3.fromRGB(28, 32, 44)
caixa.Font = Enum.Font.GothamMedium
caixa.TextSize = 15
caixa.TextColor3 = Color3.new(1, 1, 1)
caixa.PlaceholderText = if PT then "Código de prêmio" else "Reward code"
caixa.Text = ""
caixa.ClearTextOnFocus = true
caixa.Parent = gui
local c = Instance.new("UICorner")
c.CornerRadius = UDim.new(0, 10)
c.Parent = caixa

local MSG = {
	ok = if PT then "Prêmio recebido!" else "Reward claimed!",
	usado = if PT then "Você já usou esse código" else "Code already used",
	invalido = if PT then "Código inválido" else "Invalid code",
	espera = if PT then "Espere um pouco" else "Wait a moment",
}
caixa.FocusLost:Connect(function(enter)
	if enter and #caixa.Text > 0 then
		local r = Resgatar:InvokeServer(caixa.Text)
		caixa.Text = ""
		caixa.PlaceholderText = MSG[r] or MSG.invalido
	end
end)

if Cfg.Passes.VIP ~= 0 then
	local b = Instance.new("TextButton")
	b.AnchorPoint = Vector2.new(1, 0)
	b.Position = UDim2.new(1, -12, 0, 346)
	b.Size = UDim2.fromOffset(220, 40)
	b.BackgroundColor3 = Color3.fromRGB(255, 193, 7)
	b.Font = Enum.Font.FredokaOne
	b.TextSize = 16
	b.TextColor3 = Color3.fromRGB(40, 30, 0)
	b.Text = if PT then "VIP: +50% de renda" else "VIP: +50% income"
	b.Parent = gui
	local cb = c:Clone()
	cb.Parent = b
	b.Activated:Connect(function()
		MPS:PromptGamePassPurchase(plr, Cfg.Passes.VIP)
	end)
end

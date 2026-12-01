--!strict
-- Painel das missões do dia (canto direito) e pulinho dos bichos (só visual, feito no cliente).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local plr = Players.LocalPlayer
local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"
local NOME = {
	comprar = if PT then "Comprar" else "Buy",
	alimentar = if PT then Cfg.Acao.pt else Cfg.Acao.en,
	renascer = if PT then Cfg.Renascer.pt else Cfg.Renascer.en,
}

local gui = Instance.new("ScreenGui")
gui.Name = "Missoes"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")
local caixa = Instance.new("Frame")
caixa.AnchorPoint = Vector2.new(1, 0)
caixa.Position = UDim2.new(1, -12, 0, 80)
caixa.Size = UDim2.fromOffset(220, 104)
caixa.BackgroundColor3 = Color3.fromRGB(28, 32, 44)
caixa.BackgroundTransparency = 0.15
caixa.Visible = false
caixa.Parent = gui
local canto = Instance.new("UICorner")
canto.CornerRadius = UDim.new(0, 14)
canto.Parent = caixa
local titulo = Instance.new("TextLabel")
titulo.Size = UDim2.new(1, 0, 0, 24)
titulo.BackgroundTransparency = 1
titulo.Font = Enum.Font.FredokaOne
titulo.TextSize = 16
titulo.TextColor3 = Color3.fromRGB(255, 221, 87)
titulo.Text = if PT then "Missões do dia" else "Daily quests"
titulo.Parent = caixa
local linhas: { TextLabel } = {}
for i = 1, 3 do
	local t = Instance.new("TextLabel")
	t.Position = UDim2.fromOffset(10, 2 + i * 24)
	t.Size = UDim2.new(1, -20, 0, 22)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.GothamMedium
	t.TextSize = 14
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextColor3 = Color3.new(1, 1, 1)
	t.Parent = caixa
	linhas[i] = t
end

RS:WaitForChild("Missoes").OnClientEvent:Connect(function(lista)
	caixa.Visible = true
	for i, m in lista do
		local ok = m.feito >= m.meta
		linhas[i].Text = (if ok then "✔ " else "• ")
			.. NOME[m.tipo]
			.. "  "
			.. m.feito
			.. "/"
			.. m.meta
			.. "  (+"
			.. m.minutos
			.. " min)"
		linhas[i].TextColor3 = if ok then Color3.fromRGB(129, 199, 132) else Color3.new(1, 1, 1)
	end
end)

-- pulinho: cada bicho sobe e desce com fase própria
local base: { [Model]: CFrame } = setmetatable({}, { __mode = "k" }) :: any
RunService.Heartbeat:Connect(function()
	local agora = os.clock()
	for _, lote in workspace:GetChildren() do
		local pasta = lote:IsA("Model") and lote:FindFirstChild("Bichos")
		if pasta then
			for n, b in pasta:GetChildren() do
				if b:IsA("Model") and b.PrimaryPart then
					local cf = base[b]
					if not cf then
						cf = b:GetPivot()
						base[b] = cf
					end
					local alto = math.abs(math.sin(agora * 3 + n * 0.9)) * 0.6
					b:PivotTo(cf * CFrame.new(0, alto, 0) * CFrame.Angles(0, math.sin(agora + n) * 0.35, 0))
				end
			end
		end
	end
end)

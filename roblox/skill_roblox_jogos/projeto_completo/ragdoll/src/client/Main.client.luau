--!strict
-- Botão de soco (toque, clique ou tecla F), moedas e compra de poder. Inglês e português.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")

local plr = Players.LocalPlayer
local Soco = RS:WaitForChild("Soco") :: RemoteEvent
local Comprar = RS:WaitForChild("Comprar") :: RemoteFunction
local Estado = RS:WaitForChild("Estado") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local gui = Instance.new("ScreenGui")
gui.Name = "Arena"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")

local function botao(txt: string, cor: Color3, pos: UDim2, tam: UDim2): TextButton
	local b = Instance.new("TextButton")
	b.AnchorPoint = Vector2.new(1, 1)
	b.Position, b.Size = pos, tam
	b.BackgroundColor3 = cor
	b.Font = Enum.Font.FredokaOne
	b.TextSize = 22
	b.TextWrapped = true
	b.TextColor3 = Color3.new(1, 1, 1)
	b.Text = txt
	b.Parent = gui
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 16)
	c.Parent = b
	return b
end

local bater = botao(
	if PT then "SOCO" else "PUNCH",
	Color3.fromRGB(244, 67, 54),
	UDim2.new(1, -16, 1, -90),
	UDim2.fromOffset(130, 130)
)
local poder = botao("", Color3.fromRGB(76, 175, 80), UDim2.new(1, -16, 1, -230), UDim2.fromOffset(190, 60))
poder.TextSize = 16
local info = Instance.new("TextLabel")
info.AnchorPoint = Vector2.new(0.5, 0)
info.Position = UDim2.new(0.5, 0, 0, 8)
info.Size = UDim2.fromOffset(320, 44)
info.BackgroundColor3 = Color3.fromRGB(28, 32, 44)
info.BackgroundTransparency = 0.15
info.Font = Enum.Font.FredokaOne
info.TextSize = 22
info.TextColor3 = Color3.fromRGB(255, 221, 87)
info.Text = ""
info.Parent = gui
local ci = Instance.new("UICorner")
ci.CornerRadius = UDim.new(0, 14)
ci.Parent = info

local especial = botao(
	if PT then "PISÃO (poder 3)" else "SLAM (power 3)",
	Color3.fromRGB(3, 169, 244),
	UDim2.new(1, -160, 1, -90),
	UDim2.fromOffset(130, 60)
)
especial.TextSize = 15
especial.Activated:Connect(function()
	(RS:WaitForChild("Especial") :: RemoteEvent):FireServer()
end)

-- animação simples do soco: o personagem dá um pequeno avanço
local function avancar()
	local ch = plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	if raiz then
		raiz.AssemblyLinearVelocity += raiz.CFrame.LookVector * 22
	end
end

local onda = botao(
	if PT then "ONDA (poder 5)" else "WAVE (power 5)",
	Color3.fromRGB(255, 193, 7),
	UDim2.new(1, -160, 1, -156),
	UDim2.fromOffset(130, 60)
)
onda.TextSize = 15
onda.Activated:Connect(function()
	(RS:WaitForChild("Onda") :: RemoteEvent):FireServer()
end)
UIS.InputBegan:Connect(function(i, processado)
	if not processado and i.KeyCode == Enum.KeyCode.Q then
		(RS:WaitForChild("Onda") :: RemoteEvent):FireServer()
	end
end)

local katana = botao(
	if PT then "CORTE (E)" else "SLASH (E)",
	Color3.fromRGB(40, 110, 230),
	UDim2.new(1, -212, 1, -230),
	UDim2.fromOffset(130, 60)
)
katana.TextSize = 15
local function cortar()
	if plr:GetAttribute("Katana") then
		avancar()(RS:WaitForChild("Corte") :: RemoteEvent):FireServer()
	end
end
katana.Activated:Connect(cortar)
UIS.InputBegan:Connect(function(i, processado)
	if not processado and i.KeyCode == Enum.KeyCode.E then
		cortar()
	end
end)
local function verKatana()
	katana.Visible = plr:GetAttribute("Katana") == true
end
plr:GetAttributeChangedSignal("Katana"):Connect(verKatana)
verKatana()
task.spawn(function()
	local aviso = RS:WaitForChild("AvisoKatana") :: RemoteEvent
	aviso.OnClientEvent:Connect(function(precisa: number)
		info.Text = if PT
			then "A katana só sai com poder " .. precisa .. "!"
			else "You need power " .. precisa .. " to pull the katana!"
	end)
end)

local function socar()
	avancar()
	Soco:FireServer()
end
bater.Activated:Connect(socar)
UIS.InputBegan:Connect(function(i, processado)
	if not processado and i.KeyCode == Enum.KeyCode.F then
		socar()
	end
end)
poder.Activated:Connect(function()
	Comprar:InvokeServer()
end)

Estado.OnClientEvent:Connect(function(e)
	info.Text = (if PT then "Moedas " else "Coins ") .. e.moedas .. "   •   KOs " .. e.nocautes
	poder.Text = (if PT then "Poder " else "Power ") .. e.poder .. "  →  " .. (e.poder + 1) .. "\n" .. e.custo
	poder.BackgroundColor3 = if e.moedas >= e.custo then Color3.fromRGB(76, 175, 80) else Color3.fromRGB(96, 104, 122)
end)

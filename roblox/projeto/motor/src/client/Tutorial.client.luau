--!strict
-- Tutorial dos primeiros 60 segundos (dica única na tela, muda conforme o progresso) e aviso do presente diário.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local plr = Players.LocalPlayer
local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local Estado = RS:WaitForChild("Estado") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"
local primeiro = Cfg.Itens[1]

local gui = Instance.new("ScreenGui")
gui.Name = "Tutorial"
gui.ResetOnSpawn = false
gui.DisplayOrder = 5
gui.Parent = plr:WaitForChild("PlayerGui")

local dica = Instance.new("TextLabel")
dica.AnchorPoint = Vector2.new(0.5, 1)
dica.Position = UDim2.new(0.5, 0, 1, -84)
dica.Size = UDim2.fromOffset(440, 46)
dica.BackgroundColor3 = Color3.fromRGB(33, 150, 243)
dica.Font = Enum.Font.FredokaOne
dica.TextSize = 18
dica.TextWrapped = true
dica.TextColor3 = Color3.new(1, 1, 1)
dica.Visible = false
dica.Parent = gui
local c = Instance.new("UICorner")
c.CornerRadius = UDim.new(0, 12)
c.Parent = dica

local function total(itens): number
	local n = 0
	for _, q in itens do
		n += q
	end
	return n
end

local alimentou = false
local fim = false
Estado.OnClientEvent:Connect(function(e)
	if fim then
		return
	end
	if e.boost > 0 then
		alimentou = true
	end
	local n = total(e.itens)
	local txt: string?
	if e.renascimentos > 0 then
		txt = nil
	elseif n == 0 then
		txt = if PT
			then "Compre seu primeiro: " .. primeiro.pt .. " (loja à esquerda)"
			else "Buy your first " .. primeiro.en .. " (shop on the left)"
	elseif not alimentou then
		txt = if PT
			then "Toque no botão laranja para dobrar a renda!"
			else "Tap the orange button to double your income!"
	elseif n < 5 then
		txt = if PT then "Junte 5 para crescer mais rápido (" .. n .. "/5)" else "Get 5 to grow faster (" .. n .. "/5)"
	elseif e.moedas < e.custoRenascer then
		txt = if PT then "Meta: juntar o bastante para o botão roxo" else "Goal: save enough for the purple button"
	else
		txt = if PT
			then "Agora! Toque no botão roxo e ganhe bônus para sempre"
			else "Now! Tap the purple button for a permanent bonus"
	end
	if txt then
		dica.Text = txt
		dica.Visible = true
	else
		fim = true
		dica.Visible = false
	end
end)

RS:WaitForChild("Diario").OnClientEvent:Connect(function(dia: number, min: number)
	local t = dica:Clone()
	t.Visible = true
	t.BackgroundColor3 = Color3.fromRGB(76, 175, 80)
	t.AnchorPoint = Vector2.new(0.5, 0)
	t.Position = UDim2.new(0.5, 0, 0, 136)
	t.Text = if PT
		then "Presente do dia " .. dia .. "/7: +" .. min .. " minutos de renda!"
		else "Day " .. dia .. "/7 gift: +" .. min .. " minutes of income!"
	t.Parent = gui
	task.delay(5, function()
		TweenService:Create(t, TweenInfo.new(0.6), { BackgroundTransparency = 1, TextTransparency = 1 }):Play()
		task.wait(0.7)
		t:Destroy()
	end)
end)

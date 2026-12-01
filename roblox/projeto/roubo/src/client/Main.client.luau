--!strict
-- Um botão de ação (pegar, roubar, entregar, flagrante), botão de velocidade e avisos. Inglês e português.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")

local plr = Players.LocalPlayer
local Agir = RS:WaitForChild("Agir") :: RemoteEvent
local Melhorar = RS:WaitForChild("Melhorar") :: RemoteEvent
local Estado = RS:WaitForChild("Estado") :: RemoteEvent
local Aviso = RS:WaitForChild("Aviso") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local gui = Instance.new("ScreenGui")
gui.Name = "Roubo"
gui.ResetOnSpawn = false
gui.Parent = plr:WaitForChild("PlayerGui")

local function caixa(classe: string, ancora: Vector2, pos: UDim2, tam: UDim2, cor: Color3): any
	local o = Instance.new(classe) :: any
	o.AnchorPoint, o.Position, o.Size = ancora, pos, tam
	o.BackgroundColor3 = cor
	o.Font = Enum.Font.FredokaOne
	o.TextSize = 18
	o.TextWrapped = true
	o.TextColor3 = Color3.new(1, 1, 1)
	o.Text = ""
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
	UDim2.fromOffset(380, 56),
	Color3.fromRGB(28, 32, 44)
)
local acao = caixa(
	"TextButton",
	Vector2.new(1, 1),
	UDim2.new(1, -16, 1, -90),
	UDim2.fromOffset(160, 120),
	Color3.fromRGB(244, 67, 54)
)
local vel = caixa(
	"TextButton",
	Vector2.new(1, 1),
	UDim2.new(1, -16, 1, -220),
	UDim2.fromOffset(190, 54),
	Color3.fromRGB(3, 169, 244)
)
local faixa = caixa(
	"TextLabel",
	Vector2.new(0.5, 0),
	UDim2.new(0.5, 0, 0, 72),
	UDim2.fromOffset(420, 34),
	Color3.fromRGB(255, 193, 7)
)
faixa.TextColor3 = Color3.fromRGB(40, 30, 0)
faixa.Visible = false

acao.Activated:Connect(function()
	Agir:FireServer()
end)
vel.Activated:Connect(function()
	Melhorar:FireServer()
end)
UIS.InputBegan:Connect(function(i, processado)
	if not processado and i.KeyCode == Enum.KeyCode.E then
		Agir:FireServer()
	end
end)

Estado.OnClientEvent:Connect(function(e)
	info.Text = (if PT then "Moedas " else "Coins ")
		.. math.floor(e.moedas)
		.. "  (+"
		.. e.renda
		.. "/s)\n"
		.. (if PT then "Ovos " else "Eggs ")
		.. e.ovos
		.. "/"
		.. e.max
		.. (if e.escudo > 0 then (if PT then "   •   Escudo " else "   •   Shield ") .. e.escudo .. "s" else "")
	acao.Text = if e.carga ~= ""
		then (if PT then "ENTREGAR\n" else "DELIVER\n") .. e.carga
		else (if PT then "PEGAR / ROUBAR" else "GRAB / STEAL")
	vel.Text = (if PT then "Velocidade " else "Speed ") .. e.vel .. " → " .. (e.vel + 1) .. "\n" .. e.custo
	vel.BackgroundColor3 = if e.moedas >= e.custo then Color3.fromRGB(3, 169, 244) else Color3.fromRGB(96, 104, 122)
end)

local TXT = {
	roubado = if PT
		then "%s roubou um ovo seu! Corra e toque nele para recuperar!"
		else "%s stole your egg! Run and tag them to get it back!",
	seguro = if PT
		then "Seguro: um ovo igual brilha no centro, só você pode pegar (90s)"
		else "Insurance: a matching egg glows in the middle, only you can grab it (90s)",
	flagrante = if PT then "%s pegou %s em flagrante!" else "%s caught %s red-handed!",
}
Aviso.OnClientEvent:Connect(function(tipo: string, a: string, b: string)
	faixa.Text = string.format(TXT[tipo] or "%s", a, b)
	faixa.Visible = true
	task.delay(5, function()
		faixa.Visible = false
	end)
end)

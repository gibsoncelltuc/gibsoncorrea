--!strict
-- Botões de casa e de troca, e a janela da troca segura (duas confirmações, aviso de troca desigual).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")

local plr = Players.LocalPlayer
local Troca = RS:WaitForChild("Troca") :: RemoteEvent
local Casa = RS:WaitForChild("Casa") :: RemoteEvent
local PT = string.sub(plr.LocaleId, 1, 2) == "pt"

local gui = Instance.new("ScreenGui")
gui.Name = "Social"
gui.ResetOnSpawn = false
gui.DisplayOrder = 4
gui.Parent = plr:WaitForChild("PlayerGui")

local function botao(pai: Instance, txt: string, cor: Color3, pos: UDim2, tam: UDim2): TextButton
	local b = Instance.new("TextButton")
	b.Position, b.Size = pos, tam
	b.BackgroundColor3 = cor
	b.Font = Enum.Font.FredokaOne
	b.TextSize = 16
	b.TextWrapped = true
	b.TextColor3 = Color3.new(1, 1, 1)
	b.Text = txt
	b.Parent = pai
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 12)
	c.Parent = b
	return b
end

botao(
	gui,
	if PT then "MINHA CASA" else "MY HOUSE",
	Color3.fromRGB(121, 85, 72),
	UDim2.new(1, -150, 0, 84),
	UDim2.fromOffset(138, 40)
).Activated:Connect(function()
	Casa:FireServer("ir")
end)
botao(
	gui,
	if PT then "COR DA CASA" else "HOUSE COLOR",
	Color3.fromRGB(0, 150, 136),
	UDim2.new(1, -150, 0, 130),
	UDim2.fromOffset(138, 40)
).Activated:Connect(function()
	Casa:FireServer("cor")
end)
botao(
	gui,
	if PT then "TROCAR PET" else "TRADE PET",
	Color3.fromRGB(63, 81, 181),
	UDim2.new(1, -150, 0, 176),
	UDim2.fromOffset(138, 40)
).Activated:Connect(function()
	Troca:FireServer("propor")
end)

local janela = Instance.new("Frame")
janela.AnchorPoint = Vector2.new(0.5, 0.5)
janela.Position = UDim2.fromScale(0.5, 0.45)
janela.Size = UDim2.fromOffset(380, 220)
janela.BackgroundColor3 = Color3.fromRGB(28, 32, 44)
janela.Visible = false
janela.Parent = gui
local cj = Instance.new("UICorner")
cj.CornerRadius = UDim.new(0, 16)
cj.Parent = janela
local texto = Instance.new("TextLabel")
texto.Position = UDim2.fromOffset(12, 10)
texto.Size = UDim2.new(1, -24, 0, 140)
texto.BackgroundTransparency = 1
texto.Font = Enum.Font.GothamMedium
texto.TextSize = 16
texto.TextWrapped = true
texto.TextColor3 = Color3.new(1, 1, 1)
texto.Parent = janela
local sim = botao(janela, "", Color3.fromRGB(76, 175, 80), UDim2.fromOffset(16, 162), UDim2.fromOffset(170, 44))
local nao = botao(
	janela,
	if PT then "RECUSAR" else "DECLINE",
	Color3.fromRGB(244, 67, 54),
	UDim2.fromOffset(194, 162),
	UDim2.fromOffset(170, 44)
)
sim.Activated:Connect(function()
	Troca:FireServer("aceitar")
end)
nao.Activated:Connect(function()
	Troca:FireServer("recusar")
end)

local aviso = Instance.new("TextLabel")
aviso.AnchorPoint = Vector2.new(0.5, 0)
aviso.Position = UDim2.new(0.5, 0, 0, 78)
aviso.Size = UDim2.fromOffset(380, 30)
aviso.BackgroundColor3 = Color3.fromRGB(255, 193, 7)
aviso.Font = Enum.Font.FredokaOne
aviso.TextSize = 16
aviso.TextColor3 = Color3.fromRGB(40, 30, 0)
aviso.Visible = false
aviso.Parent = gui

local FIM = {
	feita = if PT then "Troca concluída!" else "Trade complete!",
	recusada = if PT then "Troca recusada" else "Trade declined",
	ninguem = if PT then "Chegue perto de outro jogador para trocar" else "Get close to another player to trade",
	sem_pet = if PT then "Os dois precisam ter um pet ativo" else "Both players need an active pet",
	saiu = if PT then "O outro jogador saiu" else "The other player left",
}

Troca.OnClientEvent:Connect(function(tipo: string, d: any)
	if tipo == "oferta" then
		janela.Visible = true
		local l = if PT
			then "Troca com "
				.. d.nome
				.. "\n\nVocê entrega: "
				.. d.voce.id
				.. " nível "
				.. d.voce.nivel
				.. "\nVocê recebe: "
				.. d.outro.id
				.. " nível "
				.. d.outro.nivel
			else "Trade with "
				.. d.nome
				.. "\n\nYou give: "
				.. d.voce.id
				.. " level "
				.. d.voce.nivel
				.. "\nYou get: "
				.. d.outro.id
				.. " level "
				.. d.outro.nivel
		if d.desigual then
			l ..= if PT
				then "\n\nATENÇÃO: os níveis são muito diferentes!"
				else "\n\nWARNING: the levels are very different!"
		end
		texto.Text = l
		sim.Text = (if PT then "ACEITAR " else "ACCEPT ") .. d.passo .. "/2"
	else
		janela.Visible = false
		aviso.Text = FIM[d] or tostring(d)
		aviso.Visible = true
		task.delay(4, function()
			aviso.Visible = false
		end)
	end
end)

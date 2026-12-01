--!strict
-- Bando e estações. Quem anda junto (até 45 studs) se cura e corre mais; o ano tem 4 estações de 5 minutos.
-- Script separado: apagar desliga.
local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")

local ESTACOES = {
	{ nome = "Spring", chao = Color3.fromRGB(96, 160, 84), nevoa = 0.25 },
	{ nome = "Summer", chao = Color3.fromRGB(150, 160, 80), nevoa = 0.2 },
	{ nome = "Autumn", chao = Color3.fromRGB(170, 120, 60), nevoa = 0.3 },
	{ nome = "Winter", chao = Color3.fromRGB(225, 232, 240), nevoa = 0.45 },
}
local chao: BasePart? = nil
for _, p in workspace:GetChildren() do
	if p:IsA("BasePart") and p.Size.X >= 600 then
		chao = p
	end
end
local atm = Lighting:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere")
atm.Parent = Lighting

local function placa(ch: Model): TextLabel?
	local raiz = ch:FindFirstChild("HumanoidRootPart")
	if not raiz then
		return nil
	end
	local bg = raiz:FindFirstChild("Bando") :: BillboardGui?
	if not bg then
		bg = Instance.new("BillboardGui")
		bg.Name = "Bando"
		bg.Size = UDim2.fromOffset(120, 26)
		bg.StudsOffset = Vector3.new(0, 5, 0)
		bg.Parent = raiz
		local t = Instance.new("TextLabel")
		t.Name = "T"
		t.Size = UDim2.fromScale(1, 1)
		t.BackgroundTransparency = 1
		t.Font = Enum.Font.FredokaOne
		t.TextScaled = true
		t.TextColor3 = Color3.fromRGB(255, 221, 87)
		t.TextStrokeTransparency = 0.3
		t.Parent = bg
	end
	return (bg :: BillboardGui):FindFirstChild("T") :: TextLabel?
end

local t = 0
while true do
	task.wait(2)
	t += 2
	local e = ESTACOES[(t // 300) % 4 + 1]
	workspace:SetAttribute("Estacao", e.nome)
	if chao then
		chao.Color = chao.Color:Lerp(e.chao, 0.05) -- troca devagar
	end
	atm.Density = e.nevoa
	local vivos = {}
	for _, p in Players:GetPlayers() do
		local ch = p.Character
		local r = ch and ch:FindFirstChild("HumanoidRootPart")
		local h = ch and ch:FindFirstChildOfClass("Humanoid")
		if ch and r and r:IsA("BasePart") and h and h.Health > 0 then
			table.insert(vivos, { ch = ch, r = r, h = h })
		end
	end
	for _, a in vivos do
		local n = 0
		for _, b in vivos do
			if a ~= b and (a.r.Position - b.r.Position).Magnitude < 45 then
				n += 1
			end
		end
		local rot = placa(a.ch)
		if rot then
			rot.Text = if n > 0 then "Pack x" .. (n + 1) else ""
		end
		if n > 0 then
			a.h.Health = math.min(a.h.MaxHealth, a.h.Health + 2 * n) -- o bando cura
		end
		a.ch:SetAttribute("Bando", n)
	end
end

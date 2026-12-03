--!strict
-- O jogador vira bicho: o corpo do avatar fica invisível e um bicho feito por código anda no lugar. A espécie muda com o nível.
local Players = game:GetService("Players")

local ESPECIES = {
	{ nivel = 1, en = "Rabbit", cor = Color3.fromRGB(230, 225, 215), orelha = 1.4 },
	{ nivel = 4, en = "Fox", cor = Color3.fromRGB(214, 110, 50), orelha = 0.7 },
	{ nivel = 8, en = "Wolf", cor = Color3.fromRGB(110, 115, 125), orelha = 0.6 },
	{ nivel = 13, en = "Bear", cor = Color3.fromRGB(110, 74, 48), orelha = 0.35 },
	{ nivel = 20, en = "Lion", cor = Color3.fromRGB(222, 176, 84), orelha = 0.4 },
}

local function especieDe(nivel: number)
	local e = ESPECIES[1]
	for _, x in ESPECIES do
		if nivel >= x.nivel then
			e = x
		end
	end
	return e
end

local function vestir(plr: Player)
	local ch = plr.Character
	local raiz = ch and ch:FindFirstChild("HumanoidRootPart") :: BasePart?
	local ls = plr:FindFirstChild("leaderstats")
	local nv = ls and ls:FindFirstChild("Level") :: IntValue?
	if not ch or not raiz or not nv then
		return
	end
	local e = especieDe(nv.Value)
	local velho = ch:FindFirstChild("Bicho")
	if velho then
		if velho:GetAttribute("Especie") == e.en then
			return
		end
		velho:Destroy()
	end
	for _, p in ch:GetDescendants() do
		if (p:IsA("BasePart") or p:IsA("Decal")) and p.Name ~= "HumanoidRootPart" then
			p.Transparency = 1
		end
	end
	local m = Instance.new("Model")
	m.Name = "Bicho"
	m:SetAttribute("Especie", e.en)
	local s = raiz.Size.X / 2 -- acompanha o tamanho do personagem
	local function peca(tam: Vector3, pos: Vector3, cor: Color3, bola: boolean)
		local p = Instance.new("Part")
		p.Shape = if bola then Enum.PartType.Ball else Enum.PartType.Block
		p.Size = tam * s
		p.Color = cor
		p.Material = Enum.Material.SmoothPlastic
		p.CanCollide = false
		p.Massless = true
		p.CFrame = raiz.CFrame * CFrame.new(pos * s)
		local w = Instance.new("WeldConstraint")
		w.Part0, w.Part1 = raiz, p
		w.Parent = p
		p.Parent = m
	end
	local escuro = e.cor:Lerp(Color3.new(0, 0, 0), 0.3)
	peca(Vector3.new(2.6, 2.4, 4), Vector3.new(0, -0.6, 0.4), e.cor, false)
	peca(Vector3.one * 2.4, Vector3.new(0, 0.6, -2), e.cor, true)
	peca(Vector3.one * 0.9, Vector3.new(0, 0.3, -3.1), e.cor:Lerp(Color3.new(1, 1, 1), 0.45), true)
	peca(Vector3.one * 0.35, Vector3.new(0, 0.45, -3.5), Color3.new(0, 0, 0), true)
	peca(Vector3.new(0.5, 0.5, 1.8), Vector3.new(0, -0.2, 2.9), escuro, false)
	for _, x in { -1, 1 } do
		peca(Vector3.one * 0.35, Vector3.new(x * 0.6, 1, -2.9), Color3.new(0, 0, 0), true)
		peca(Vector3.new(0.5, 1.6 * e.orelha, 0.3), Vector3.new(x * 0.7, 1.6 + 0.8 * e.orelha, -1.8), escuro, false)
		for _, z in { -1, 1 } do
			peca(Vector3.new(0.7, 1.8, 0.7), Vector3.new(x * 0.9, -2.1, 0.4 + z * 1.3), escuro, false)
		end
	end
	m.Parent = ch
end

Players.PlayerAdded:Connect(function(plr)
	plr.CharacterAdded:Connect(function()
		task.wait(1.2) -- depois do tamanho ser aplicado
		vestir(plr)
	end)
	local ls = plr:WaitForChild("leaderstats", 10)
	local nv = ls and ls:WaitForChild("Level", 10)
	if nv then
		(nv :: IntValue).Changed:Connect(function()
			task.wait(0.3)
			vestir(plr)
		end)
	end
end)

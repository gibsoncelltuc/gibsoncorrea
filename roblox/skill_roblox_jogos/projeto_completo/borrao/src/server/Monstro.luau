-- O Borrão: personagem original de desenho animado dos anos 30 (estilo "mangueira de borracha"),
-- cabeça de tinta preta com cartola torta, máscara branca, olhos de "torta" e sorriso largo de dentes,
-- braços finos e compridos demais, luvas brancas e sapatões. Escorre tinta e deixa poças por onde passa.
-- Montado com peças (funciona sem importar nada). Se existir ReplicatedStorage.VFXMeshes.Borrao (o FBX do
-- Blender, modelos3d/fazer_borrao.py), a cabeça usa a malha dele.
-- Uso: local m = Monstro.criar(posicao); Monstro.animar(m, dt, velocidade)
local Monstro = {}

local PRETO = Color3.fromRGB(12, 12, 12)
local BRANCO = Color3.fromRGB(235, 232, 225)
local CINZA = Color3.fromRGB(120, 118, 115)

local function peca(m: Model, nome: string, forma: Enum.PartType, tam: Vector3, cor: Color3): Part
	local p = Instance.new("Part")
	p.Name = nome
	p.Shape = forma
	p.Size = tam
	p.Color = cor
	p.Material = Enum.Material.SmoothPlastic
	p.CanCollide = false
	p.CanQuery = false
	p.Massless = true
	p.CastShadow = true
	p.Parent = m
	return p
end

-- solda com C0 que pode ser animado depois
local function soldar(a: BasePart, b: BasePart, c0: CFrame, nome: string?): Weld
	local w = Instance.new("Weld")
	w.Name = nome or (b.Name .. "Solda")
	w.Part0 = a
	w.Part1 = b
	w.C0 = c0
	w.Parent = a
	return w
end

function Monstro.criar(pos: Vector3): Model
	local m = Instance.new("Model")
	m.Name = "Borrao"
	local raiz = Instance.new("Part")
	raiz.Name = "HumanoidRootPart"
	raiz.Size = Vector3.new(3, 4, 2)
	raiz.Transparency = 1
	raiz.CanCollide = true
	raiz.CFrame = CFrame.new(pos + Vector3.new(0, 5, 0))
	raiz.Parent = m

	-- tronco em forma de pera e calção cinza com dois botões
	local tronco = peca(m, "Tronco", Enum.PartType.Ball, Vector3.new(3.4, 4.2, 2.8), PRETO)
	soldar(raiz, tronco, CFrame.new(0, 0.6, 0))
	local calcao = peca(m, "Calcao", Enum.PartType.Ball, Vector3.new(3.8, 2.6, 3.1), CINZA)
	soldar(tronco, calcao, CFrame.new(0, -1.6, 0))
	for _, x in { -0.7, 0.7 } do
		local b = peca(m, "Botao", Enum.PartType.Ball, Vector3.new(0.6, 0.8, 0.3), BRANCO)
		soldar(calcao, b, CFrame.new(x, 0.1, -1.45))
	end

	-- pescoço fino e cabeça grande
	local pesc = peca(m, "Pescoco", Enum.PartType.Cylinder, Vector3.new(1.4, 0.6, 0.6), PRETO)
	soldar(tronco, pesc, CFrame.new(0, 2.4, 0) * CFrame.Angles(0, 0, math.rad(90)))
	local cab = peca(m, "Cabeca", Enum.PartType.Ball, Vector3.new(4.4, 4.2, 4.2), PRETO)
	cab:SetAttribute("Cabeca", true)
	local soldaCab = soldar(tronco, cab, CFrame.new(0, 4.0, 0), "Pescoco")
	local mascara = peca(m, "Mascara", Enum.PartType.Ball, Vector3.new(3.6, 2.8, 1.4), BRANCO)
	soldar(cab, mascara, CFrame.new(0, -0.5, -1.65))
	-- olhos de "torta": oval preto com um corte branco
	for _, x in { -0.75, 0.75 } do
		local o = peca(m, "Olho", Enum.PartType.Ball, Vector3.new(0.75, 1.5, 0.4), PRETO)
		soldar(mascara, o, CFrame.new(x, 0.55, -0.6))
		local brilho = peca(m, "Brilho", Enum.PartType.Block, Vector3.new(0.18, 0.5, 0.1), BRANCO)
		soldar(o, brilho, CFrame.new(x * 0.15, 0.2, -0.2) * CFrame.Angles(0, 0, math.rad(25)))
	end
	-- sorriso: boca preta larga e uma fileira de dentes
	local boca = peca(m, "Boca", Enum.PartType.Ball, Vector3.new(3, 0.95, 0.5), PRETO)
	soldar(mascara, boca, CFrame.new(0, -0.6, -0.5))
	for k = -3, 3 do
		local d = peca(m, "Dente", Enum.PartType.Block, Vector3.new(0.32, 0.42, 0.12), BRANCO)
		soldar(boca, d, CFrame.new(k * 0.38, 0.12 - math.abs(k) * 0.03, -0.22) * CFrame.Angles(0, 0, math.rad(k * 3)))
	end
	-- cartola torta
	local aba = peca(m, "Aba", Enum.PartType.Cylinder, Vector3.new(0.25, 4, 4), PRETO)
	soldar(cab, aba, CFrame.new(0.4, 2, 0) * CFrame.Angles(0, 0, math.rad(90 + 14)))
	local copa = peca(m, "Copa", Enum.PartType.Cylinder, Vector3.new(1.8, 2.4, 2.4), PRETO)
	soldar(aba, copa, CFrame.new(0.9, 0, 0))
	local fita = peca(m, "Fita", Enum.PartType.Cylinder, Vector3.new(0.45, 2.5, 2.5), BRANCO)
	soldar(aba, fita, CFrame.new(0.5, 0, 0))
	-- tinta escorrendo da cabeça
	for k, x in { -1.4, 0.2, 1.2 } do
		local g = peca(m, "Gota", Enum.PartType.Cylinder, Vector3.new(1.2 + k * 0.6, 0.35, 0.35), PRETO)
		soldar(cab, g, CFrame.new(x, -1.8 - k * 0.3, 0.6) * CFrame.Angles(0, 0, math.rad(90)))
	end

	-- braços compridos (mangueira) com luvas de 3 dedos; ombro é o ponto da solda animada
	local bracos = {}
	for _, s in { -1, 1 } do
		local ombro = peca(m, "Ombro", Enum.PartType.Ball, Vector3.new(0.7, 0.7, 0.7), PRETO)
		local w = soldar(tronco, ombro, CFrame.new(s * 1.6, 1.2, 0), s < 0 and "OmbroE" or "OmbroD")
		local braco = peca(m, "Braco", Enum.PartType.Cylinder, Vector3.new(6.2, 0.45, 0.45), PRETO)
		soldar(ombro, braco, CFrame.new(s * 0.4, -3.1, 0) * CFrame.Angles(0, 0, math.rad(90 + s * 6)))
		local luva = peca(m, "Luva", Enum.PartType.Ball, Vector3.new(1.5, 1.4, 1.3), BRANCO)
		soldar(ombro, luva, CFrame.new(s * 0.75, -6.3, 0))
		for f = -1, 1 do
			local dedo = peca(m, "Dedo", Enum.PartType.Cylinder, Vector3.new(0.9, 0.42, 0.42), BRANCO)
			soldar(luva, dedo, CFrame.new(f * 0.42, -0.75, -0.2) * CFrame.Angles(0, 0, math.rad(90)))
		end
		table.insert(bracos, w)
	end

	-- pernas finas e sapatões
	local pernas = {}
	for _, s in { -1, 1 } do
		local quadril = peca(m, "Quadril", Enum.PartType.Ball, Vector3.new(0.6, 0.6, 0.6), PRETO)
		local w = soldar(calcao, quadril, CFrame.new(s * 0.9, -1, 0), s < 0 and "QuadrilE" or "QuadrilD")
		local perna = peca(m, "Perna", Enum.PartType.Cylinder, Vector3.new(2.2, 0.45, 0.45), PRETO)
		soldar(quadril, perna, CFrame.new(0, -1.1, 0) * CFrame.Angles(0, 0, math.rad(90)))
		local sapato = peca(m, "Sapato", Enum.PartType.Ball, Vector3.new(1.7, 1.2, 2.8), CINZA)
		soldar(quadril, sapato, CFrame.new(0, -2.4, -0.6))
		table.insert(pernas, w)
	end

	-- malha do Blender (opcional): ReplicatedStorage.VFXMeshes.Borrao troca só a CABEÇA (o corpo segue animado)
	local GIRO_MALHA = 0 -- se a cara aparecer virada para trás no Studio, troque para math.pi
	local rs = game:GetService("ReplicatedStorage")
	local pastaMesh = rs:FindFirstChild("VFXMeshes")
	local malha = pastaMesh and pastaMesh:FindFirstChild("Borrao")
	if malha and malha:IsA("MeshPart") then
		local c = malha:Clone()
		c.Name = "CabecaMalha"
		c.Anchored = false
		c.CanCollide = false
		c.CanQuery = false
		c.Massless = true
		c.Parent = m
		soldar(cab, c, CFrame.Angles(0, GIRO_MALHA, 0))
		local daCabeca = {
			Cabeca = true,
			Mascara = true,
			Olho = true,
			Brilho = true,
			Boca = true,
			Dente = true,
			Aba = true,
			Copa = true,
			Fita = true,
			Gota = true,
		}
		for _, d in m:GetChildren() do
			if d:IsA("Part") and daCabeca[d.Name] then
				d.Transparency = 1
			end
		end
	end

	local hum = Instance.new("Humanoid")
	hum.HipHeight = 3
	hum.WalkSpeed = 11
	hum.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	hum.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
	hum.MaxHealth = math.huge
	hum.Health = math.huge
	hum.BreakJointsOnDeath = false
	hum.Parent = m
	m.PrimaryPart = raiz
	m.Parent = workspace
	raiz:SetNetworkOwner(nil)

	m:SetAttribute("Fase", 0)
	local dados = { bracos = bracos, pernas = pernas, cabeca = soldaCab, c0 = {} }
	for _, w in { bracos[1], bracos[2], pernas[1], pernas[2], soldaCab } do
		dados.c0[w] = w.C0
	end
	Monstro[m] = dados
	return m
end

-- andar de desenho antigo: braços balançando muito, pernas em tesoura, cabeça quicando e inclinando
function Monstro.animar(m: Model, dt: number, vel: number)
	local d = Monstro[m]
	if not d then
		return
	end
	local f = (m:GetAttribute("Fase") :: number) + dt * (2 + vel * 0.35)
	m:SetAttribute("Fase", f)
	local amp = math.clamp(vel / 14, 0.15, 1.2)
	d.bracos[1].C0 = d.c0[d.bracos[1]] * CFrame.Angles(math.sin(f) * 0.9 * amp, 0, -0.15)
	d.bracos[2].C0 = d.c0[d.bracos[2]] * CFrame.Angles(-math.sin(f) * 0.9 * amp, 0, 0.15)
	d.pernas[1].C0 = d.c0[d.pernas[1]] * CFrame.Angles(-math.sin(f) * 0.7 * amp, 0, 0)
	d.pernas[2].C0 = d.c0[d.pernas[2]] * CFrame.Angles(math.sin(f) * 0.7 * amp, 0, 0)
	d.cabeca.C0 = d.c0[d.cabeca]
		* CFrame.new(0, math.abs(math.sin(f)) * 0.5 * amp, 0)
		* CFrame.Angles(0, 0, math.sin(f * 0.5) * 0.18)
end

function Monstro.remover(m: Model)
	Monstro[m] = nil
	m:Destroy()
end

return Monstro

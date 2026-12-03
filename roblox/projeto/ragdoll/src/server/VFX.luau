--!strict
-- Efeito de golpe em camadas, como os criadores de VFX ensinam: clarão, anel 3D que cresce (onda de choque),
-- faíscas, poeira no chão e tremida de câmera em quem está perto. Tudo some sozinho. Sem sangue.
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")

local Tremer = RS:FindFirstChild("Tremer") :: RemoteEvent?
if not Tremer then
	local t = Instance.new("RemoteEvent")
	t.Name = "Tremer"
	t.Parent = RS
	Tremer = t
end

local VFX = {}

local function peca(forma: Enum.PartType, tam: Vector3, cf: CFrame, cor: Color3): Part
	local p = Instance.new("Part")
	p.Shape = forma
	p.Size = tam
	p.CFrame = cf
	p.Color = cor
	p.Material = Enum.Material.Neon
	p.Anchored, p.CanCollide, p.CanQuery, p.CastShadow = true, false, false, false
	p.Parent = workspace
	return p
end

local function sumir(p: BasePart, tam: Vector3, tempo: number)
	TweenService
		:Create(
			p,
			TweenInfo.new(tempo, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
			{ Size = tam, Transparency = 1 }
		)
		:Play()
	Debris:AddItem(p, tempo + 0.05)
end

-- força de 0 a 1 controla o tamanho de tudo
function VFX.golpe(pos: Vector3, cor: Color3, forca: number)
	local f = math.clamp(forca, 0.2, 1)
	-- 1) clarão
	local flash = peca(Enum.PartType.Ball, Vector3.one * 2, CFrame.new(pos), Color3.new(1, 1, 1))
	sumir(flash, Vector3.one * (6 + 8 * f), 0.18)
	-- 2) anel de onda de choque, deitado
	local anel =
		peca(Enum.PartType.Cylinder, Vector3.new(0.3, 3, 3), CFrame.new(pos) * CFrame.Angles(0, 0, math.rad(90)), cor)
	anel.Transparency = 0.2
	sumir(anel, Vector3.new(0.1, 14 + 22 * f, 14 + 22 * f), 0.35)
	-- 3) faíscas
	local a = Instance.new("Attachment")
	local base = peca(Enum.PartType.Block, Vector3.one * 0.2, CFrame.new(pos), cor)
	base.Transparency = 1
	a.Parent = base
	local fa = Instance.new("ParticleEmitter")
	fa.Color = ColorSequence.new(Color3.new(1, 1, 1), cor)
	fa.LightEmission = 1
	fa.Size = NumberSequence.new(0.5, 0)
	fa.Lifetime = NumberRange.new(0.2, 0.45)
	fa.Speed = NumberRange.new(30, 60)
	fa.SpreadAngle = Vector2.new(180, 180)
	fa.Drag = 6
	fa.Enabled = false
	fa.Parent = a
	fa:Emit(math.floor(18 + 30 * f))
	-- 4) poeira no chão
	local po = Instance.new("ParticleEmitter")
	po.Color = ColorSequence.new(Color3.fromRGB(200, 200, 210))
	po.Transparency = NumberSequence.new(0.4, 1)
	po.Size = NumberSequence.new(1.5, 4)
	po.Lifetime = NumberRange.new(0.5, 0.9)
	po.Speed = NumberRange.new(8, 16)
	po.SpreadAngle = Vector2.new(180, 10)
	po.Enabled = false
	po.Parent = a
	po:Emit(math.floor(6 + 10 * f))
	Debris:AddItem(base, 1.2)
	-- 5) tremida de câmera em quem está a até 40 studs
	for _, plr in Players:GetPlayers() do
		local r = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		if r and (r.Position - pos).Magnitude < 40 then
			(Tremer :: RemoteEvent):FireClient(plr, 0.25 + 0.5 * f)
		end
	end
end

-- rastro que segue o braço durante o soco
function VFX.rastro(braco: BasePart, cor: Color3)
	local a0 = Instance.new("Attachment")
	a0.Position = Vector3.new(0, 0.6, 0)
	a0.Parent = braco
	local a1 = Instance.new("Attachment")
	a1.Position = Vector3.new(0, -0.6, 0)
	a1.Parent = braco
	local t = Instance.new("Trail")
	t.Attachment0, t.Attachment1 = a0, a1
	t.Color = ColorSequence.new(Color3.new(1, 1, 1), cor)
	t.Transparency = NumberSequence.new(0.1, 1)
	t.Lifetime = 0.18
	t.LightEmission = 1
	t.Parent = braco
	Debris:AddItem(t, 0.3)
	Debris:AddItem(a0, 0.3)
	Debris:AddItem(a1, 0.3)
end

-- ---------- ONDA DE ENERGIA EM 3D ----------
-- Combina modelo 3D (feito no Blender: projeto/modelos3d) com efeitos do Roblox, como no reel de yorusdevs.
-- Se os modelos importados estiverem em ReplicatedStorage > VFXMeshes (MeshParts "CabecaOnda", "AnelChoque",
-- "CabecaGelo"), eles são usados; se não, a onda é montada com peças simples e funciona igual.
VFX.TIPOS = {
	energia = { cor = Color3.fromRGB(255, 214, 90), cabeca = "CabecaOnda" },
	gelo = { cor = Color3.fromRGB(160, 230, 255), cabeca = "CabecaGelo" },
	fogo = { cor = Color3.fromRGB(255, 110, 40), cabeca = "CabecaOnda" },
	raio = { cor = Color3.fromRGB(140, 160, 255), cabeca = "CabecaOnda" },
	sombra = { cor = Color3.fromRGB(150, 70, 220), cabeca = "CabecaOnda" },
	aura = { cor = Color3.fromRGB(255, 120, 200), cabeca = "CabecaOnda" },
}

local function modelo(nome: string): BasePart?
	local pasta = RS:FindFirstChild("VFXMeshes")
	local m = pasta and pasta:FindFirstChild(nome)
	if m and m:IsA("BasePart") then
		local c = m:Clone()
		c.Anchored, c.CanCollide, c.CanQuery, c.CastShadow = true, false, false, false
		c.Material = Enum.Material.Neon
		return c
	end
	return nil
end

-- dispara a onda; quando ela passa perto de um alvo, chama aoAcertar(alvoModel). Devolve logo.
function VFX.onda(origem: CFrame, tipo: string, alcance: number, aoAcertar: ((Model) -> ())?, alvos: { Model }?)
	local t = VFX.TIPOS[tipo] or VFX.TIPOS.energia
	local cor = t.cor
	local grupo = Instance.new("Folder")
	grupo.Name = "Onda"
	grupo.Parent = workspace
	-- núcleo branco quente
	local nucleo = peca(Enum.PartType.Ball, Vector3.one * 3, origem, Color3.new(1, 1, 1))
	nucleo.Parent = grupo
	-- cabeça 3D (modelo do Blender ou bola de reserva)
	local cabeca = modelo(t.cabeca) or peca(Enum.PartType.Ball, Vector3.new(5, 5, 7), origem, cor)
	cabeca.Color = cor
	cabeca.Transparency = 0.15
	cabeca.Parent = grupo
	-- rastro que fica para trás
	local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
	a0.Position, a1.Position = Vector3.new(0, 1.6, 0), Vector3.new(0, -1.6, 0)
	a0.Parent, a1.Parent = nucleo, nucleo
	local rastro = Instance.new("Trail")
	rastro.Attachment0, rastro.Attachment1 = a0, a1
	rastro.Color = ColorSequence.new(Color3.new(1, 1, 1), cor)
	rastro.Transparency = NumberSequence.new(0, 1)
	rastro.LightEmission = 1
	rastro.Lifetime = 0.35
	rastro.WidthScale = NumberSequence.new(1, 0.2)
	rastro.Parent = nucleo
	-- faíscas e linhas de vento saindo da cabeça
	local fa = Instance.new("ParticleEmitter")
	fa.Color = ColorSequence.new(Color3.new(1, 1, 1), cor)
	fa.LightEmission = 1
	fa.Size = NumberSequence.new(0.6, 0)
	fa.Lifetime = NumberRange.new(0.15, 0.35)
	fa.Speed = NumberRange.new(10, 25)
	fa.SpreadAngle = Vector2.new(60, 60)
	fa.Rate = 120
	fa.Parent = a0
	local luz = Instance.new("PointLight")
	luz.Color, luz.Range, luz.Brightness = cor, 22, 4
	luz.Parent = nucleo

	local acertados: { [Model]: boolean } = {}
	task.spawn(function()
		local dist, vel, ultimoAnel, quadro = 0, 120, 0, 0
		local RunService = game:GetService("RunService")
		while dist < alcance do
			local dt = RunService.Heartbeat:Wait()
			dist += vel * dt
			quadro += 1
			local cf = origem * CFrame.new(0, 0, -dist)
			nucleo.CFrame = cf
			-- a cabeça "pisca" de forma a cada poucos quadros, como no vídeo
			local pulso = 1 + 0.15 * math.sin(quadro * 1.7)
			cabeca.CFrame = cf * CFrame.new(0, 0, -1.5) * CFrame.Angles(math.rad(-90), quadro * 0.4, 0)
			if cabeca:IsA("MeshPart") then
				cabeca.Size = Vector3.new(4, 6, 4) * pulso
			else
				cabeca.Size = Vector3.new(5, 5, 7) * pulso
			end
			-- anéis de choque deixados no caminho
			if dist - ultimoAnel > 9 then
				ultimoAnel = dist
				local anel = modelo("AnelChoque") or peca(Enum.PartType.Cylinder, Vector3.new(0.3, 4, 4), cf, cor)
				anel.Color = cor
				anel.CFrame = cf
					* (
						if anel:IsA("MeshPart")
							then CFrame.Angles(math.rad(90), 0, 0)
							else CFrame.Angles(0, math.rad(90), 0)
					)
				anel.Parent = workspace
				sumir(anel, if anel:IsA("MeshPart") then Vector3.new(12, 1, 12) else Vector3.new(0.1, 12, 12), 0.3)
			end
			-- acerto
			if aoAcertar and alvos then
				for _, m in alvos do
					local r = m:FindFirstChild("HumanoidRootPart") :: BasePart?
					if r and not acertados[m] and (r.Position - cf.Position).Magnitude < 7 then
						acertados[m] = true
						VFX.golpe(r.Position, cor, 0.8)
						task.spawn(aoAcertar, m)
					end
				end
			end
		end
		VFX.golpe(nucleo.Position, cor, 1)
		fa.Enabled = false
		sumir(cabeca, cabeca.Size * 1.8, 0.2)
		sumir(nucleo, Vector3.one * 8, 0.2)
		Debris:AddItem(grupo, 0.6)
	end)
end

-- CORTE DE KATANA: meia-lua azul brilhante na frente do jogador, faíscas e linhas de vento.
-- O brilho é feito aqui, no Roblox, e não no modelo 3D (lição do reel "da foto para espada").
function VFX.corte(cf: CFrame, cor: Color3, raio: number)
	local n = 9
	for i = 0, n - 1 do
		local a = math.rad(-70 + i * (140 / (n - 1)))
		local seg = peca(
			Enum.PartType.Block,
			Vector3.new(0.25, 0.35 + 0.5 * math.sin(math.pi * i / (n - 1)), raio * 0.32),
			cf * CFrame.Angles(0, a, 0) * CFrame.new(0, 0, -raio * 0.6) * CFrame.Angles(0, math.rad(90), math.rad(12)),
			if i % 3 == 0 then Color3.new(1, 1, 1) else cor
		)
		seg.Transparency = 1
		task.delay(i * 0.012, function()
			seg.Transparency = 0.05
			sumir(seg, seg.Size * Vector3.new(0.2, 0.4, 1.6), 0.28)
		end)
	end
	local a = Instance.new("Attachment")
	a.WorldCFrame = cf * CFrame.new(0, 0, -raio * 0.6)
	a.Parent = workspace.Terrain
	local f = Instance.new("ParticleEmitter")
	f.Color = ColorSequence.new(cor, Color3.new(1, 1, 1))
	f.LightEmission = 1
	f.Size = NumberSequence.new(0.35, 0)
	f.Lifetime = NumberRange.new(0.2, 0.4)
	f.Speed = NumberRange.new(18, 34)
	f.SpreadAngle = Vector2.new(70, 20)
	f.Enabled = false
	f.Parent = a
	f:Emit(26)
	Debris:AddItem(a, 0.6)
end

return VFX

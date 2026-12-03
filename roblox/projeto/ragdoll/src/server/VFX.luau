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

return VFX

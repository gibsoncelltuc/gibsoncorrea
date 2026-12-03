--!strict
-- "Construção mágica" (como o reel da ponte que se monta sozinha): cópias brilhantes de cada peça voam do céu,
-- giram e encaixam no lugar, de baixo para cima; no encaixe sai uma faísca e a peça real aparece.
-- A peça real nunca sai do lugar (só fica invisível até a cópia chegar), então posições e colisões continuam certas.
-- Uso: Construir.animar(modeloOuPeca, segundos)
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")

local Construir = {}
local OURO = Color3.fromRGB(255, 236, 170)

local function faisca(pos: Vector3)
	local a = Instance.new("Part")
	a.Anchored = true
	a.CanCollide = false
	a.CanQuery = false
	a.Transparency = 1
	a.Size = Vector3.one
	a.Position = pos
	local f = Instance.new("ParticleEmitter")
	f.Color = ColorSequence.new(OURO)
	f.LightEmission = 1
	f.Size = NumberSequence.new(0.5, 0)
	f.Lifetime = NumberRange.new(0.2, 0.45)
	f.Speed = NumberRange.new(5, 11)
	f.SpreadAngle = Vector2.new(180, 180)
	f.Enabled = false
	f.Parent = a
	a.Parent = workspace
	f:Emit(8)
	Debris:AddItem(a, 0.7)
end

function Construir.animar(modelo: Instance, duracao: number?)
	local partes: { BasePart } = {}
	if modelo:IsA("BasePart") then
		table.insert(partes, modelo)
	end
	for _, p in modelo:GetDescendants() do
		if p:IsA("BasePart") then
			table.insert(partes, p)
		end
	end
	if #partes == 0 then
		return
	end
	table.sort(partes, function(a, b)
		return a.Position.Y < b.Position.Y
	end)
	local passo = (duracao or 1.6) / #partes
	for i, p in partes do
		local transp = p.Transparency
		if transp >= 1 then
			continue
		end
		p.LocalTransparencyModifier = 0
		p.Transparency = 1
		local final = p.CFrame
		local voo = Instance.new("Part")
		voo.Anchored = true
		voo.CanCollide = false
		voo.CanQuery = false
		voo.CastShadow = false
		voo.Shape = if p:IsA("Part") then p.Shape else Enum.PartType.Block
		voo.Size = p.Size
		voo.Material = Enum.Material.Neon
		voo.Color = OURO
		voo.Transparency = 1
		voo.CFrame = final
			* CFrame.new(math.random(-6, 6), 14 + math.random() * 8, math.random(-6, 6))
			* CFrame.Angles(math.random() * 3, math.random() * 3, 0)
		voo.Parent = workspace
		task.delay(i * passo, function()
			if not p.Parent then
				voo:Destroy()
				return
			end
			voo.Transparency = 0.2
			local ida = TweenService:Create(
				voo,
				TweenInfo.new(0.45, Enum.EasingStyle.Back, Enum.EasingDirection.Out),
				{ CFrame = final }
			)
			ida:Play()
			ida.Completed:Wait()
			faisca(final.Position)
			p.Transparency = transp
			local some = TweenService:Create(voo, TweenInfo.new(0.5), { Transparency = 1, Size = p.Size * 1.08 })
			some:Play()
			Debris:AddItem(voo, 0.6)
		end)
	end
end

return Construir

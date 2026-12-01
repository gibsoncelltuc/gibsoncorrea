--!strict
-- Arena que muda de regra a cada 3 minutos. Script separado: apagar desliga.
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local Aviso = Instance.new("RemoteEvent")
Aviso.Name = "Regra"
Aviso.Parent = RS

local chao: BasePart? = nil
for _, p in workspace:GetChildren() do
	if p:IsA("BasePart") and p.Size.X >= 200 and p.Size.Y <= 6 then
		chao = p
	end
end
local corNormal = if chao then chao.Color else Color3.new(1, 1, 1)
local GRAV = workspace.Gravity

local REGRAS = {
	{ en = "Normal arena", pt = "Arena normal" },
	{ en = "LOW GRAVITY", pt = "GRAVIDADE BAIXA" },
	{ en = "ICE FLOOR", pt = "CHÃO DE GELO" },
	{ en = "STRONG WIND", pt = "VENTO FORTE" },
	{ en = "TRAMPOLINE FLOOR", pt = "CHÃO DE CAMA ELÁSTICA" },
}

local atual = 1
local function aplicar(i: number)
	atual = i
	workspace.Gravity = if i == 2 then GRAV * 0.35 else GRAV
	if chao then
		chao.Color = if i == 3
			then Color3.fromRGB(200, 235, 255)
			elseif i == 5 then Color3.fromRGB(255, 140, 180)
			else corNormal
		chao.CustomPhysicalProperties = if i == 3
			then PhysicalProperties.new(0.9, 0.02, 0.2)
			elseif i == 5 then PhysicalProperties.new(0.7, 0.3, 1, 1, 100)
			else PhysicalProperties.new(0.7, 0.3, 0.5)
	end
	Aviso:FireAllClients(REGRAS[i])
end

Players.PlayerAdded:Connect(function(plr)
	task.wait(3)
	Aviso:FireClient(plr, REGRAS[atual])
end)

task.spawn(function()
	local dir = Vector3.new(1, 0, 0)
	while true do
		task.wait(0.5)
		if atual == 4 then -- vento empurra todo mundo para o mesmo lado
			for _, p in Players:GetPlayers() do
				local r = p.Character and p.Character:FindFirstChild("HumanoidRootPart")
				if r and r:IsA("BasePart") then
					r.AssemblyLinearVelocity += dir * 9
				end
			end
		else
			dir = CFrame.Angles(0, math.random() * math.pi * 2, 0).LookVector
		end
	end
end)

local n = 0
while true do
	aplicar(if n == 0 then 1 else math.random(2, #REGRAS))
	n += 1
	task.wait(180)
end

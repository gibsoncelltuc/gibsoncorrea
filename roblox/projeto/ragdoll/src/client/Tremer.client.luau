--!strict
-- Tremida curta de câmera quando um golpe acontece perto do jogador.
local RS = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local forca, ate = 0, 0
RS:WaitForChild("Tremer").OnClientEvent:Connect(function(f: number)
	forca, ate = math.max(forca, f), os.clock() + 0.25
end)
RunService.RenderStepped:Connect(function()
	if os.clock() < ate then
		local cam = workspace.CurrentCamera
		local k = forca * (ate - os.clock()) / 0.25
		cam.CFrame *= CFrame.new((math.random() - 0.5) * k, (math.random() - 0.5) * k, 0)
	else
		forca = 0
	end
end)

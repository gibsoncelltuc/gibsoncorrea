--!strict
-- Presente diário: uma vez por dia, com sequência de até 7 dias (cada dia vale mais minutos de renda).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local DSS = game:GetService("DataStoreService")
local SSS = game:GetService("ServerScriptService")

local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local Dar = SSS:WaitForChild("DarMinutos") :: BindableEvent
local ok, Store = pcall(function()
	return DSS:GetDataStore("diario_v1_" .. Cfg.Id)
end)

local Aviso = Instance.new("RemoteEvent")
Aviso.Name = "Diario"
Aviso.Parent = RS

local MINUTOS = { 5, 8, 12, 16, 20, 25, 40 }

Players.PlayerAdded:Connect(function(plr)
	task.wait(4) -- espera o salvamento principal carregar
	local hoje = os.time() // 86400
	local reg = { dia = 0, seq = 0 }
	if ok then
		pcall(function()
			local v = Store:GetAsync("u" .. plr.UserId)
			if type(v) == "table" then
				reg.dia, reg.seq = tonumber(v.dia) or 0, tonumber(v.seq) or 0
			end
		end)
	end
	if reg.dia == hoje or not plr.Parent then
		return
	end
	reg.seq = if reg.dia == hoje - 1 then math.min(reg.seq + 1, 7) else 1
	reg.dia = hoje
	Dar:Fire(plr, MINUTOS[reg.seq])
	Aviso:FireClient(plr, reg.seq, MINUTOS[reg.seq])
	if ok then
		pcall(function()
			Store:SetAsync("u" .. plr.UserId, reg)
		end)
	end
end)

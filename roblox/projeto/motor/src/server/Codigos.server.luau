--!strict
-- Códigos de resgate (um uso por jogador) e passe VIP (+50% de renda e etiqueta no nome). Script separado: apagar desliga.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SSS = game:GetService("ServerScriptService")
local DSS = game:GetService("DataStoreService")
local MPS = game:GetService("MarketplaceService")

local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local Dar = SSS:WaitForChild("DarMinutos") :: BindableEvent
local ok, Store = pcall(function()
	return DSS:GetDataStore("codigos_v1_" .. Cfg.Id)
end)

local Resgatar = Instance.new("RemoteFunction")
Resgatar.Name = "Resgatar"
Resgatar.Parent = RS

local usados: { [Player]: { [string]: boolean } } = {}
local ultimo: { [Player]: number } = {}

local function vip(plr: Player)
	local id = Cfg.Passes.VIP
	if id == 0 then
		return
	end
	local tem, r = pcall(MPS.UserOwnsGamePassAsync, MPS, plr.UserId, id)
	if tem and r then
		plr:SetAttribute("MultVip", 1.5)
		plr:SetAttribute("VIP", true)
	end
end

Players.PlayerAdded:Connect(function(plr)
	local u = {}
	if ok then
		pcall(function()
			local v = Store:GetAsync("u" .. plr.UserId)
			if type(v) == "table" then
				u = v
			end
		end)
	end
	usados[plr] = u
	vip(plr)
	plr.CharacterAdded:Connect(function(ch)
		if plr:GetAttribute("VIP") then
			local hum = ch:WaitForChild("Humanoid", 5)
			if hum and hum:IsA("Humanoid") then
				hum.DisplayName = "[VIP] " .. plr.DisplayName
			end
		end
	end)
end)
Players.PlayerRemoving:Connect(function(plr)
	usados[plr], ultimo[plr] = nil, nil
end)
MPS.PromptGamePassPurchaseFinished:Connect(function(plr, id, comprou)
	if comprou and id == Cfg.Passes.VIP then
		plr:SetAttribute("MultVip", 1.5)
		plr:SetAttribute("VIP", true)
	end
end)

Resgatar.OnServerInvoke = function(plr: Player, texto: any): any
	local u = usados[plr]
	if not u or type(texto) ~= "string" or os.clock() - (ultimo[plr] or 0) < 2 then
		return "espera"
	end
	ultimo[plr] = os.clock()
	local cod = string.upper(string.sub(texto, 1, 24))
	local min = Cfg.Codigos[cod]
	if not min then
		return "invalido"
	end
	if u[cod] then
		return "usado"
	end
	u[cod] = true
	Dar:Fire(plr, min)
	if ok then
		pcall(function()
			Store:SetAsync("u" .. plr.UserId, u)
		end)
	end
	return "ok"
end

--!strict
-- Loja no estilo dos líderes (para jogos fora do motor): oferta de entrada, pacotes de moedas,
-- turbo x2, boost do servidor, presente para amigo e VIP. Preencha os ids ao criar os itens no Creator Hub; 0 = escondido.
local PRODUTOS = { Inicial = 0, Turbo = 0, BoostServidor = 0, Presente = 0, Moedas1 = 0, Moedas2 = 0, Moedas3 = 0 }
local MOEDAS = { Inicial = 2500, Presente = 1500, Moedas1 = 500, Moedas2 = 3000, Moedas3 = 20000 }
local VIP = 0 -- id do passe VIP

local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local MPS = game:GetService("MarketplaceService")
local SSS = game:GetService("ServerScriptService")
local DarMoedas = SSS:WaitForChild("DarMoedas") :: BindableEvent

local cfg = Instance.new("StringValue")
cfg.Name = "LojaConfig"
local partes = { "VIP=" .. VIP }
for k, v in PRODUTOS do
	table.insert(partes, k .. "=" .. v)
end
cfg.Value = table.concat(partes, ",")
cfg.Parent = RS
local PresenteAlvo = Instance.new("RemoteEvent")
PresenteAlvo.Name = "PresenteAlvo"
PresenteAlvo.Parent = RS
local Aviso = Instance.new("RemoteEvent")
Aviso.Name = "AvisoLoja"
Aviso.Parent = RS
local alvo: { [Player]: number } = {}
PresenteAlvo.OnServerEvent:Connect(function(plr, id: any)
	if type(id) == "number" then
		alvo[plr] = id
	end
end)

local function turbo(plr: Player, s: number)
	plr:SetAttribute("TurboAte", math.max(os.time(), (plr:GetAttribute("TurboAte") :: number?) or 0) + s)
end
local function vip(plr: Player)
	if VIP ~= 0 then
		local ok, tem = pcall(MPS.UserOwnsGamePassAsync, MPS, plr.UserId, VIP)
		if ok and tem then
			plr:SetAttribute("MultVip", 1.5)
		end
	end
end
Players.PlayerAdded:Connect(vip)
MPS.PromptGamePassPurchaseFinished:Connect(function(plr, id, comprou)
	if comprou and id == VIP then
		plr:SetAttribute("MultVip", 1.5)
	end
end)

MPS.ProcessReceipt = function(info)
	local plr = Players:GetPlayerByUserId(info.PlayerId)
	if not plr then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	local sss = game:GetService("ServerScriptService")
	if info.ProductId ~= 0 and info.ProductId == sss:GetAttribute("ProdutoGiros") then -- 3 giros da roleta
		(sss:WaitForChild("DarGiros") :: BindableEvent):Fire(plr, 3)
		return Enum.ProductPurchaseDecision.PurchaseGranted
	end
	for nome, id in PRODUTOS do
		if id ~= 0 and id == info.ProductId then
			if nome == "Turbo" then
				turbo(plr, 600)
			elseif nome == "BoostServidor" then
				workspace:SetAttribute(
					"BoostServidorAte",
					math.max(os.time(), (workspace:GetAttribute("BoostServidorAte") :: number?) or 0) + 600
				)
				Aviso:FireAllClients("servidor", plr.DisplayName)
			elseif nome == "Presente" then
				local o = Players:GetPlayerByUserId(alvo[plr] or 0)
				if o and o ~= plr then
					DarMoedas:Fire(o, MOEDAS.Presente)
					Aviso:FireClient(o, "recebeu", plr.DisplayName)
					Aviso:FireClient(plr, "enviou", o.DisplayName)
				else
					DarMoedas:Fire(plr, MOEDAS.Presente)
				end
			else
				DarMoedas:Fire(plr, MOEDAS[nome] or 0)
				if nome == "Inicial" then
					turbo(plr, 1500)
				end
			end
			return Enum.ProductPurchaseDecision.PurchaseGranted
		end
	end
	return Enum.ProductPurchaseDecision.NotProcessedYet
end

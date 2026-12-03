--!strict
-- Loja de visual dentro do jogo: o jogador PROVA e COMPRA itens de avatar (UGC) sem sair do jogo.
-- O dono do jogo recebe 40% de comissão de todo item de avatar vendido dentro dele (regra do Roblox),
-- mesmo que o item seja de outro criador. Itens próprios com o tema do jogo rendem a comissão + a parte do criador.
-- Lista: ponha os IDs dos itens (o número no link do item no Mercado). Lista vazia = botão da loja não aparece.
local ITENS: { number } = {
	-- exemplo: 1234567890,
}

local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local MPS = game:GetService("MarketplaceService")

local ok, Cfg = pcall(function()
	return require(RS:WaitForChild("Shared", 2):WaitForChild("Config", 2))
end)
if ok and type(Cfg) == "table" and type(Cfg.Avatar) == "table" and #Cfg.Avatar > 0 then
	ITENS = Cfg.Avatar
end

local Provar = Instance.new("RemoteEvent")
Provar.Name = "Provador"
Provar.Parent = RS
local lista = Instance.new("StringValue")
lista.Name = "LojaAvatarItens"
lista.Value = table.concat(ITENS, ",")
lista.Parent = RS

local permitido: { [number]: boolean } = {}
for _, id in ITENS do
	permitido[id] = true
end
-- tipo do item -> campo da HumanoidDescription
local CAMPO = {
	[8] = "HatAccessory",
	[41] = "HairAccessory",
	[42] = "FaceAccessory",
	[43] = "NeckAccessory",
	[44] = "ShouldersAccessory",
	[45] = "FrontAccessory",
	[46] = "BackAccessory",
	[47] = "WaistAccessory",
	[11] = "Shirt",
	[12] = "Pants",
	[2] = "GraphicTShirt",
}
local tipos: { [number]: number } = {}
local original: { [Player]: HumanoidDescription } = {}
local ultimo: { [Player]: number } = {}

Provar.OnServerEvent:Connect(function(plr, id: any)
	local hum = plr.Character and plr.Character:FindFirstChildOfClass("Humanoid")
	if not hum or os.clock() - (ultimo[plr] or 0) < 0.6 then
		return
	end
	ultimo[plr] = os.clock()
	if id == "tirar" then
		if original[plr] then
			pcall(hum.ApplyDescription, hum, original[plr])
		end
		return
	end
	if type(id) ~= "number" or not permitido[id] then
		return
	end
	if not tipos[id] then
		local okInfo, info = pcall(MPS.GetProductInfo, MPS, id, Enum.InfoType.Asset)
		tipos[id] = if okInfo and info then info.AssetTypeId else 0
	end
	local campo = CAMPO[tipos[id]]
	if not campo then
		return
	end
	local okD, desc = pcall(hum.GetAppliedDescription, hum)
	if not okD or not desc then
		return
	end
	original[plr] = original[plr] or desc:Clone()
	if campo == "Shirt" or campo == "Pants" or campo == "GraphicTShirt" then
		(desc :: any)[campo] = id
	else
		local atual = (desc :: any)[campo] :: string
		if not string.find("," .. atual .. ",", "," .. id .. ",", 1, true) then
			(desc :: any)[campo] = if atual == "" then tostring(id) else atual .. "," .. id
		end
	end
	pcall(hum.ApplyDescription, hum, desc)
end)

Players.PlayerRemoving:Connect(function(plr)
	original[plr], ultimo[plr] = nil, nil
end)

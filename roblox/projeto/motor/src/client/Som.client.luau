--!strict
-- Sons de compra, de alimentar e de renascer. Usa sons que já vêm com o Roblox; trocar pelos ids próprios depois.
local RS = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")

local Estado = RS:WaitForChild("Estado") :: RemoteEvent

local function som(id: string, volume: number): Sound
	local s = Instance.new("Sound")
	s.SoundId = id
	s.Volume = volume
	s.Parent = SoundService
	return s
end
local comprar = som("rbxasset://sounds/electronicpingshort.wav", 0.5)
local alimentar = som("rbxasset://sounds/button.wav", 0.6)
local renascer = som("rbxasset://sounds/victory.wav", 0.7)

local antes: { itens: number, boost: number, ren: number }? = nil
Estado.OnClientEvent:Connect(function(e)
	local n = 0
	for _, q in e.itens do
		n += q
	end
	if antes then
		if e.renascimentos > antes.ren then
			renascer:Play()
		elseif n > antes.itens then
			comprar:Play()
		elseif e.boost > antes.boost + 5 then
			alimentar:Play()
		end
	end
	antes = { itens = n, boost = e.boost, ren = e.renascimentos }
end)

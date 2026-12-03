--!strict
-- Missões do dia: três objetivos simples; cada um paga minutos de renda. O progresso vale para a sessão de jogo.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SSS = game:GetService("ServerScriptService")

local Dar = SSS:WaitForChild("DarMinutos") :: BindableEvent
local Evento = SSS:WaitForChild("EventoJogador") :: BindableEvent
local Aviso = Instance.new("RemoteEvent")
Aviso.Name = "Missoes"
Aviso.Parent = RS

local LISTA = {
	{ tipo = "comprar", meta = 10, minutos = 6 },
	{ tipo = "alimentar", meta = 5, minutos = 8 },
	{ tipo = "renascer", meta = 1, minutos = 20 },
}
local prog: { [Player]: { [string]: number } } = {}

local function mandar(plr: Player)
	local p = prog[plr]
	if p then
		local out = {}
		for i, m in LISTA do
			out[i] = { tipo = m.tipo, meta = m.meta, minutos = m.minutos, feito = math.min(p[m.tipo] or 0, m.meta) }
		end
		Aviso:FireClient(plr, out)
	end
end

Players.PlayerAdded:Connect(function(plr)
	prog[plr] = {}
	task.wait(5)
	mandar(plr)
end)
Players.PlayerRemoving:Connect(function(plr)
	prog[plr] = nil
end)

Evento.Event:Connect(function(plr: Player, tipo: string)
	local p = prog[plr]
	if not p then
		return
	end
	for _, m in LISTA do
		if m.tipo == tipo then
			local antes = p[tipo] or 0
			p[tipo] = antes + 1
			if antes < m.meta and antes + 1 >= m.meta then
				Dar:Fire(plr, m.minutos)
			end
			mandar(plr)
		end
	end
end)

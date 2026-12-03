--!strict
-- Troca segura (dupla confirmação e aviso de troca desigual), casa de cada jogador e fala do pet.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SSS = game:GetService("ServerScriptService")

local PetAtivo = SSS:WaitForChild("PetAtivo") :: BindableFunction
local TrocarPets = SSS:WaitForChild("TrocarPets") :: BindableFunction
local Cuidou = SSS:WaitForChild("Cuidou") :: BindableEvent
local Construir = require(script.Parent:WaitForChild("Construir"))

local Troca = Instance.new("RemoteEvent")
Troca.Name = "Troca"
Troca.Parent = RS
local Casa = Instance.new("RemoteEvent")
Casa.Name = "Casa"
Casa.Parent = RS

-- ---------- troca ----------
type T = { a: Player, b: Player, passo: number, ok: { [Player]: number }, criada: number }
local trocas: { [Player]: T } = {}

local function fim(t: T, motivo: string)
	trocas[t.a], trocas[t.b] = nil, nil
	Troca:FireClient(t.a, "fim", motivo)
	Troca:FireClient(t.b, "fim", motivo)
end

local function mostrar(t: T)
	local pa, pb = PetAtivo:Invoke(t.a), PetAtivo:Invoke(t.b)
	if not pa or not pb then
		fim(t, "sem_pet")
		return
	end
	local desigual = math.max(pa.nivel, pb.nivel) >= 2 * math.min(pa.nivel, pb.nivel) + 2
	Troca:FireClient(
		t.a,
		"oferta",
		{ voce = pa, outro = pb, nome = t.b.DisplayName, passo = t.passo, desigual = desigual }
	)
	Troca:FireClient(
		t.b,
		"oferta",
		{ voce = pb, outro = pa, nome = t.a.DisplayName, passo = t.passo, desigual = desigual }
	)
end

Troca.OnServerEvent:Connect(function(plr, acao: any)
	local t = trocas[plr]
	if acao == "propor" and not t then
		local raiz = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local perto: Player?, dist = nil, 20
		for _, o in Players:GetPlayers() do
			local r = o.Character and o.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
			if o ~= plr and raiz and r and not trocas[o] and (r.Position - raiz.Position).Magnitude < dist then
				perto, dist = o, (r.Position - raiz.Position).Magnitude
			end
		end
		if perto then
			local nova: T = { a = plr, b = perto, passo = 1, ok = {}, criada = os.clock() }
			trocas[plr], trocas[perto] = nova, nova
			mostrar(nova)
		else
			Troca:FireClient(plr, "fim", "ninguem")
		end
	elseif acao == "recusar" and t then
		fim(t, "recusada")
	elseif acao == "aceitar" and t then
		if os.clock() - t.criada < 3 then -- 3 segundos para ler antes de poder aceitar
			return
		end
		t.ok[plr] = t.passo
		if t.ok[t.a] == t.passo and t.ok[t.b] == t.passo then
			if t.passo == 1 then
				t.passo, t.criada = 2, os.clock() -- segunda confirmação, com nova espera
				mostrar(t)
			else
				local feito = TrocarPets:Invoke(t.a, t.b)
				fim(t, if feito then "feita" else "sem_pet")
			end
		end
	end
end)
Players.PlayerRemoving:Connect(function(plr)
	if trocas[plr] then
		fim(trocas[plr], "saiu")
	end
end)

-- ---------- casa ----------
local casas: { [Player]: Model } = {}
local vagas: { Player? } = table.create(20)
local CORES = {
	Color3.fromRGB(255, 205, 210),
	Color3.fromRGB(187, 222, 251),
	Color3.fromRGB(200, 230, 201),
	Color3.fromRGB(255, 236, 179),
	Color3.fromRGB(225, 190, 231),
}

local function parede(m: Model, tam: Vector3, pos: Vector3, cor: Color3, mat: Enum.Material)
	local p = Instance.new("Part")
	p.Anchored = true
	p.Size, p.Position, p.Color, p.Material = tam, pos, cor, mat
	p.Parent = m
	return p
end

local function construir(plr: Player, cor: number)
	local velha = casas[plr]
	local idx = if velha then velha:GetAttribute("Vaga") :: number else 0
	if velha then
		velha:Destroy()
	else
		for i = 1, 20 do
			if vagas[i] == nil then
				idx = i
				break
			end
		end
		vagas[idx] = plr
	end
	local ang = (idx - 1) / 20 * math.pi * 2
	local c = Vector3.new(math.cos(ang) * 150, 0, math.sin(ang) * 150)
	local m = Instance.new("Model")
	m.Name = "Casa_" .. plr.UserId
	m:SetAttribute("Vaga", idx)
	m:SetAttribute("Cor", cor)
	local piso = parede(
		m,
		Vector3.new(26, 1, 22),
		c + Vector3.new(0, 0.5, 0),
		Color3.fromRGB(190, 150, 110),
		Enum.Material.WoodPlanks
	)
	parede(m, Vector3.new(26, 12, 1), c + Vector3.new(0, 7, -11), CORES[cor], Enum.Material.SmoothPlastic)
	parede(m, Vector3.new(1, 12, 22), c + Vector3.new(-13, 7, 0), CORES[cor], Enum.Material.SmoothPlastic)
	parede(m, Vector3.new(1, 12, 22), c + Vector3.new(13, 7, 0), CORES[cor], Enum.Material.SmoothPlastic)
	parede(m, Vector3.new(28, 1, 24), c + Vector3.new(0, 13.5, 0), Color3.fromRGB(180, 80, 70), Enum.Material.Slate)
	parede(m, Vector3.new(6, 1, 5), c + Vector3.new(-8, 1.5, -6), Color3.fromRGB(255, 255, 255), Enum.Material.Fabric).Name =
		"Caminha"
	local placa = Instance.new("BillboardGui")
	placa.Size = UDim2.fromOffset(200, 36)
	placa.StudsOffset = Vector3.new(0, 16, 0)
	placa.Parent = piso
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = Color3.new(1, 1, 1)
	t.TextStrokeTransparency = 0.3
	t.Text = plr.DisplayName
	t.Parent = placa
	m.PrimaryPart = piso
	m.Parent = workspace
	Construir.animar(m, 2.4)
	casas[plr] = m
end

Players.PlayerAdded:Connect(function(plr)
	construir(plr, 1)
end)
Players.PlayerRemoving:Connect(function(plr)
	if casas[plr] then
		vagas[casas[plr]:GetAttribute("Vaga")] = nil
		casas[plr]:Destroy()
		casas[plr] = nil
	end
end)
Casa.OnServerEvent:Connect(function(plr, acao: any)
	local casa = casas[plr]
	if not casa then
		return
	end
	if acao == "ir" and plr.Character then
		plr.Character:PivotTo(CFrame.new((casa.PrimaryPart :: BasePart).Position + Vector3.new(0, 5, 6)))
	elseif acao == "cor" then
		construir(plr, (casa:GetAttribute("Cor") :: number) % #CORES + 1)
	end
end)

-- ---------- fala do pet ----------
local FALAS = {
	food = {
		en = { "Yummy!", "More, please!", "I feel stronger!" },
		pt = { "Que delícia!", "Quero mais!", "Estou mais forte!" },
	},
	play = {
		en = { "That was fun!", "Again, again!", "You are my best friend!" },
		pt = { "Foi divertido!", "De novo, de novo!", "Você é meu melhor amigo!" },
	},
}
local gerador: any = nil
pcall(function()
	gerador = Instance.new("TextGenerator")
	gerador.SystemPrompt =
		"You are a cute baby creature in a kids pet game. Reply with ONE short happy sentence of at most 8 words."
	gerador.Parent = workspace
end)
local ultima = 0

local function balao(plr: Player, txt: string)
	local pet = workspace:FindFirstChild("Pet_" .. plr.UserId)
	if not pet then
		return
	end
	local velho = pet:FindFirstChild("Fala")
	if velho then
		velho:Destroy()
	end
	local bg = Instance.new("BillboardGui")
	bg.Name = "Fala"
	bg.Size = UDim2.fromOffset(220, 40)
	bg.StudsOffset = Vector3.new(0, 4, 0)
	bg.Parent = pet
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundColor3 = Color3.new(1, 1, 1)
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = Color3.fromRGB(40, 40, 60)
	t.Text = txt
	t.Parent = bg
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 12)
	c.Parent = t
	task.delay(3, function()
		bg:Destroy()
	end)
end

Cuidou.Event:Connect(function(plr: Player, tipo: string)
	local pt = string.sub(plr.LocaleId, 1, 2) == "pt"
	local lista = if pt then FALAS[tipo].pt else FALAS[tipo].en
	local reserva = lista[math.random(#lista)]
	if not gerador or os.clock() - ultima < 1 then
		balao(plr, reserva)
		return
	end
	ultima = os.clock()
	task.spawn(function()
		local ok, r = pcall(function()
			return gerador:GenerateTextAsync({
				UserPrompt = "Your owner just gave you "
					.. (if tipo == "food" then "food" else "playtime")
					.. ". React in "
					.. (if pt then "Brazilian Portuguese" else "English")
					.. ".",
				MaxTokens = 24,
			})
		end)
		local txt = if ok
				and r
				and type(r.GeneratedText) == "string"
				and #r.GeneratedText > 1
				and #r.GeneratedText < 70
			then r.GeneratedText
			else reserva
		balao(plr, txt)
	end)
end)

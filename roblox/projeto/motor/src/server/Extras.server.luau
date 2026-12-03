--!strict
-- Exclusivos do motor: talento sem limite (multiplica a renda para sempre) e cruzamento (filhote único de cor misturada).
-- Script separado: apagar este arquivo desliga os dois recursos sem mexer no resto.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SSS = game:GetService("ServerScriptService")
local DSS = game:GetService("DataStoreService")

local Cfg = require(RS:WaitForChild("Shared"):WaitForChild("Config"))
local Gastar = SSS:WaitForChild("Gastar") :: BindableFunction
local Dar = SSS:WaitForChild("DarMinutos") :: BindableEvent
local ok, Store = pcall(function()
	return DSS:GetDataStore("extras_v1_" .. Cfg.Id)
end)

-- salvamento seguro (regras da skill roblox-datastores): UpdateAsync com até 3 tentativas
local function gravar(store: any, chave: string, valor: any)
	for tentativa = 1, 3 do
		local ok = pcall(function()
			store:UpdateAsync(chave, function()
				return valor
			end)
		end)
		if ok then
			return
		end
		task.wait(2 ^ tentativa + math.random())
	end
	error("falha ao salvar " .. chave)
end

local Pedido = Instance.new("RemoteFunction")
Pedido.Name = "Extras"
Pedido.Parent = RS
local Aviso = Instance.new("RemoteEvent")
Aviso.Name = "ExtrasEstado"
Aviso.Parent = RS

type Reg = { talento: number, filhotes: { { r: number, g: number, b: number, nome: string } }, cruzou: number }
local reg: { [Player]: Reg } = {}
local SILABAS = { "lu", "ka", "ro", "mi", "zu", "ta", "bo", "ne", "fi", "ra", "po", "ko", "sa", "ti", "mo" }
local rng = Random.new()

local function custoTalento(n: number): number
	return math.floor(1000 * 3 ^ n)
end

local function mandar(plr: Player)
	local r = reg[plr]
	if r then
		plr:SetAttribute("Mult", 1 + r.talento * 0.25)
		Aviso:FireClient(plr, {
			talento = r.talento,
			custo = custoTalento(r.talento),
			filhotes = #r.filhotes,
			espera = math.max(0, 600 - (os.time() - r.cruzou)),
		})
	end
end

local function desenhar(plr: Player)
	local r = reg[plr]
	local lote = workspace:FindFirstChild("Lote_" .. plr.UserId)
	local base = lote and (lote :: Model).PrimaryPart
	if not r or not base then
		return
	end
	local velho = lote:FindFirstChild("Filhotes")
	if velho then
		velho:Destroy()
	end
	local pasta = Instance.new("Folder")
	pasta.Name = "Filhotes"
	pasta.Parent = lote
	for i, f in r.filhotes do
		if i > 12 then
			break
		end
		local p = Instance.new("Part")
		p.Shape = Enum.PartType.Ball
		p.Size = Vector3.one * 2.2
		p.Color = Color3.new(f.r, f.g, f.b)
		p.Material = Enum.Material.SmoothPlastic
		p.Anchored, p.CanCollide = true, false
		p.Position = base.Position + Vector3.new(-26 + (i - 1) * 4.6, 2.2, 27)
		p.Parent = pasta
		local bg = Instance.new("BillboardGui")
		bg.Size = UDim2.fromOffset(110, 26)
		bg.StudsOffset = Vector3.new(0, 2.2, 0)
		bg.Parent = p
		local t = Instance.new("TextLabel")
		t.Size = UDim2.fromScale(1, 1)
		t.BackgroundTransparency = 1
		t.Font = Enum.Font.FredokaOne
		t.TextScaled = true
		t.TextColor3 = Color3.new(1, 1, 1)
		t.TextStrokeTransparency = 0.3
		t.Text = f.nome
		t.Parent = bg
	end
end

local function salvar(plr: Player)
	local r = reg[plr]
	if r and ok then
		if not plr:GetAttribute("SemSave_" .. script.Name) then
			pcall(function()
				gravar(Store, "u" .. plr.UserId, r)
			end)
		end
	end
end

Pedido.OnServerInvoke = function(plr: Player, tipo: any): any
	local r = reg[plr]
	if not r then
		return false
	end
	if tipo == "talento" then
		if Gastar:Invoke(plr, custoTalento(r.talento)) then
			r.talento += 1
			mandar(plr)
			return true
		end
	elseif tipo == "cruzar" then
		if os.time() - r.cruzou >= 600 then -- um filhote a cada 10 minutos
			r.cruzou = os.time()
			local a, b = Cfg.Itens[rng:NextInteger(1, #Cfg.Itens)].cor, Cfg.Itens[rng:NextInteger(1, #Cfg.Itens)].cor
			local c = a:Lerp(b, rng:NextNumber(0.25, 0.75))
			local nome = SILABAS[rng:NextInteger(1, #SILABAS)] .. SILABAS[rng:NextInteger(1, #SILABAS)]
			nome = string.upper(string.sub(nome, 1, 1)) .. string.sub(nome, 2)
			table.insert(r.filhotes, 1, { r = c.R, g = c.G, b = c.B, nome = nome })
			while #r.filhotes > 60 do
				table.remove(r.filhotes)
			end
			Dar:Fire(plr, 5 + math.min(#r.filhotes, 30)) -- quanto maior a coleção, maior o prêmio
			desenhar(plr)
			mandar(plr)
			return nome
		end
	elseif tipo == "estado" then
		mandar(plr)
		return true
	end
	return false
end

-- Item do dia (peixe do dia, herói do dia, prato do dia): rende o triplo; igual para o mundo todo, troca à meia-noite UTC
task.spawn(function()
	while true do
		local dia = os.time() // 86400
		workspace:SetAttribute("ItemDoDia", Cfg.Itens[dia % #Cfg.Itens + 1].id)
		task.wait(60)
	end
end)

Players.PlayerAdded:Connect(function(plr)
	local r: Reg = { talento = 0, filhotes = {}, cruzou = 0 }
	if ok then
		local okCarga = pcall(function()
			local v = Store:GetAsync("u" .. plr.UserId)
			if type(v) == "table" then
				r.talento = tonumber(v.talento) or 0
				r.cruzou = tonumber(v.cruzou) or 0
				if type(v.filhotes) == "table" then
					r.filhotes = v.filhotes
				end
			end
		end)
		if not okCarga then
			plr:SetAttribute("SemSave_" .. script.Name, true) -- não salvar por cima do que não carregou
		end
	end
	reg[plr] = r
	task.wait(3)
	mandar(plr)
	desenhar(plr)
end)
Players.PlayerRemoving:Connect(function(plr)
	salvar(plr)
	reg[plr] = nil
end)
game:BindToClose(function()
	for _, p in Players:GetPlayers() do
		salvar(p)
	end
end)

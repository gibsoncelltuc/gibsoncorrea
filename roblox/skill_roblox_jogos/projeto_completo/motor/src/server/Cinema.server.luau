--!strict
-- Acabamento de cinema (como o reel da ponte que se constrói sozinha): luz de fim de tarde, névoa com brilho,
-- raios de sol, bloom, correção de cor, profundidade de campo leve e nuvens. Escolha o clima em CLIMA.
-- Obs.: a tecnologia de luz "Future" já vem ligada no arquivo .rbxlx (no Studio: Lighting > Technology > Future).
local Cfg = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config"))
local CLIMA = ({ Pescaria = "oceano", MaisUmAnime = "entardecer", Mercadinho = "dia", CrieUmBicho = "entardecer" })[Cfg.Id]
	or "entardecer" -- entardecer | dia | noite_terror | oceano

local Lighting = game:GetService("Lighting")
local Terrain = workspace:FindFirstChildOfClass("Terrain")

local PRESETS = {
	entardecer = {
		hora = 17.6,
		brilho = 2.6,
		ambiente = Color3.fromRGB(70, 60, 90),
		externo = Color3.fromRGB(120, 100, 140),
		nevoa = Color3.fromRGB(255, 190, 200),
		decai = Color3.fromRGB(120, 90, 160),
		densidade = 0.33,
		brilhoNevoa = 1.2,
		sat = 0.18,
		tint = Color3.fromRGB(255, 236, 225),
		raios = 0.12,
		bloom = 1.1,
	},
	dia = {
		hora = 14,
		brilho = 3,
		ambiente = Color3.fromRGB(90, 90, 100),
		externo = Color3.fromRGB(140, 140, 150),
		nevoa = Color3.fromRGB(200, 220, 255),
		decai = Color3.fromRGB(120, 150, 200),
		densidade = 0.25,
		brilhoNevoa = 0.6,
		sat = 0.12,
		tint = Color3.fromRGB(255, 250, 245),
		raios = 0.08,
		bloom = 0.9,
	},
	noite_terror = {
		hora = 0.3,
		brilho = 0.6,
		ambiente = Color3.fromRGB(10, 10, 20),
		externo = Color3.fromRGB(20, 20, 40),
		nevoa = Color3.fromRGB(40, 50, 70),
		decai = Color3.fromRGB(10, 10, 20),
		densidade = 0.48,
		brilhoNevoa = 0.2,
		sat = -0.15,
		tint = Color3.fromRGB(200, 215, 255),
		raios = 0.0,
		bloom = 1.3,
	},
	oceano = {
		hora = 16.5,
		brilho = 2.8,
		ambiente = Color3.fromRGB(70, 90, 110),
		externo = Color3.fromRGB(110, 140, 170),
		nevoa = Color3.fromRGB(190, 220, 255),
		decai = Color3.fromRGB(80, 130, 190),
		densidade = 0.3,
		brilhoNevoa = 0.9,
		sat = 0.15,
		tint = Color3.fromRGB(240, 250, 255),
		raios = 0.1,
		bloom = 1.0,
	},
}
local p = PRESETS[CLIMA] or PRESETS.entardecer

Lighting.ClockTime = p.hora
Lighting.Brightness = p.brilho
Lighting.Ambient = p.ambiente
Lighting.OutdoorAmbient = p.externo
Lighting.EnvironmentDiffuseScale = 1
Lighting.EnvironmentSpecularScale = 1
Lighting.GlobalShadows = true
Lighting.ShadowSoftness = 0.25
Lighting.ExposureCompensation = 0.1

local function efeito(classe: string, nome: string): any
	local e = Lighting:FindFirstChild(nome) or Lighting:FindFirstChildOfClass(classe) or Instance.new(classe)
	e.Name = nome
	e.Parent = Lighting
	return e
end

local atm = efeito("Atmosphere", "CinemaAtmosfera")
atm.Density = p.densidade
atm.Offset = 0.25
atm.Color = p.nevoa
atm.Decay = p.decai
atm.Glare = p.brilhoNevoa
atm.Haze = 1.6

local bloom = efeito("BloomEffect", "CinemaBloom")
bloom.Intensity = p.bloom
bloom.Size = 36
bloom.Threshold = 0.92

local raios = efeito("SunRaysEffect", "CinemaRaios")
raios.Intensity = p.raios
raios.Spread = 0.6

local cor = efeito("ColorCorrectionEffect", "CinemaCor")
cor.Contrast = 0.12
cor.Saturation = p.sat
cor.TintColor = p.tint

local dof = efeito("DepthOfFieldEffect", "CinemaFoco")
dof.FarIntensity = 0.18
dof.FocusDistance = 60
dof.InFocusRadius = 70
dof.NearIntensity = 0

if Terrain and CLIMA ~= "noite_terror" then
	local nuvens = Terrain:FindFirstChildOfClass("Clouds") or Instance.new("Clouds")
	nuvens.Cover = 0.55
	nuvens.Density = 0.6
	nuvens.Color = p.tint
	nuvens.Parent = Terrain
end

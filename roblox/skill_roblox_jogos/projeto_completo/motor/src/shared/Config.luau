--!strict
-- Troque JOGO para publicar outro jogo com o mesmo motor.
local JOGO = "CrieUmBicho" -- CrieUmBicho | Pescaria | MaisUmAnime | Mercadinho
local jogos = script.Parent:WaitForChild("jogos")
local cfg = require(jogos:WaitForChild(JOGO))
cfg.Id = JOGO
return cfg

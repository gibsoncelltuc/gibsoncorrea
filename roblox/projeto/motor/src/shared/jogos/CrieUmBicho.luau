-- Jogo 1 (mundo): "Raise a Wild Pack". Crie um bando de bichos selvagens que respondem.
return {
	Titulo = { en = "Raise an Alpha", pt = "Crie um Alfa" },
	Moeda = { en = "Paws", pt = "Patas" },
	Acao = { en = "Feed the pack", pt = "Alimentar o bando" },
	Renascer = { en = "New territory", pt = "Novo território" },
	RenascerBase = 50000, -- custo do 1o renascimento; multiplica por 4 a cada um
	BonusRenascer = 0.5, -- +50% de renda por renascimento
	BoostSegundos = 45, -- alimentar dobra a renda por este tempo
	Chao = Color3.fromRGB(96, 150, 84),
	Itens = {
		{
			id = "cub",
			en = "Wolf Cub",
			pt = "Filhote de Lobo",
			custo = 25,
			renda = 1,
			cor = Color3.fromRGB(150, 150, 160),
			tam = 2,
		},
		{
			id = "fox",
			en = "Red Fox",
			pt = "Raposa",
			custo = 200,
			renda = 6,
			cor = Color3.fromRGB(214, 110, 50),
			tam = 2.4,
		},
		{
			id = "wolf",
			en = "Grey Wolf",
			pt = "Lobo Cinzento",
			custo = 1500,
			renda = 35,
			cor = Color3.fromRGB(110, 115, 125),
			tam = 3,
		},
		{
			id = "lynx",
			en = "Lynx",
			pt = "Lince",
			custo = 9000,
			renda = 160,
			cor = Color3.fromRGB(196, 160, 110),
			tam = 3.2,
		},
		{
			id = "bear",
			en = "Brown Bear",
			pt = "Urso Pardo",
			custo = 60000,
			renda = 800,
			cor = Color3.fromRGB(110, 74, 48),
			tam = 4.5,
		},
		{
			id = "lion",
			en = "Lion",
			pt = "Leão",
			custo = 400000,
			renda = 4200,
			cor = Color3.fromRGB(222, 176, 84),
			tam = 4.2,
		},
		{
			id = "raptor",
			en = "Raptor",
			pt = "Raptor",
			custo = 3000000,
			renda = 24000,
			cor = Color3.fromRGB(70, 140, 110),
			tam = 4.8,
		},
		{
			id = "alpha",
			en = "Alpha Direwolf",
			pt = "Lobo Alfa Gigante",
			custo = 25000000,
			renda = 150000,
			cor = Color3.fromRGB(40, 44, 60),
			tam = 6,
		},
	},
	-- Falas curtas do bicho ao ser alimentado (sem conversa livre: mantem a idade indicada baixa).
	Falas = {
		en = {
			"Thanks, boss!",
			"More, please!",
			"The pack is strong today.",
			"I smell a new territory...",
			"Awoo!",
			"You are the best alpha.",
		},
		pt = {
			"Valeu, chefe!",
			"Quero mais!",
			"O bando está forte hoje.",
			"Sinto cheiro de território novo...",
			"Auuu!",
			"Você é o melhor alfa.",
		},
	},
	-- Preencha os ids depois de criar os itens no Creator Hub (0 = desligado). Nada de sorteio pago.
	Passes = { RendaDobrada = 0, AlimentarAutomatico = 0, VIP = 0 },
	-- loja de visual: IDs dos itens de avatar (UGC) vendidos no jogo. Vazio = loja escondida.
	Avatar = {},
	-- códigos de resgate: nome = minutos de renda. Trocar a cada meta de curtidas.
	Codigos = { WELCOME = 10, BRASIL = 10 },
	Produtos = {
		Moedas0 = 0,
		Moedas1 = 0,
		Moedas2 = 0,
		Moedas3 = 0,
		Moedas4 = 0,
		Moedas5 = 0,
		Inicial = 0,
		Turbo = 0,
		BoostServidor = 0,
		Presente = 0,
	}, -- pacotes: 10, 60 e 400 minutos de renda
}

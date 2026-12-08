import { useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, copiar, toast } from './comuns';
import { MOEDAS } from '../core/redes';
import { contatos, salvarContatos } from '../core/carteira';

const USDT_SOL = MOEDAS.find((m) => m.chave === 'sol:USDT')!;

export function Pix() {
  const { voltar, end, abrir } = useApp();
  const [aba, setAba] = useState<'colocar' | 'tirar' | 'golpe'>('colocar');
  return (
    <div className="tela sem-menu">
      <Topo titulo="Pix ↔ cripto" voltar={voltar} />
      <div className="chips">
        <button className={'chip' + (aba === 'colocar' ? ' ativo' : '')} onClick={() => setAba('colocar')}>Colocar dinheiro</button>
        <button className={'chip' + (aba === 'tirar' ? ' ativo' : '')} onClick={() => setAba('tirar')}>Tirar para o banco</button>
        <button className={'chip' + (aba === 'golpe' ? ' ativo' : '')} onClick={() => setAba('golpe')}>Não cair em golpe</button>
      </div>

      {aba === 'colocar' && (
        <>
          <div className="cartao destaque">
            <b>Como funciona:</b> você paga um Pix para uma corretora autorizada, ela te entrega dólar digital (USDT) e você manda para o seu Vortyx. O dinheiro fica com você, fora de banco, na blockchain.
          </div>
          <ol className="passos">
            <li>Abra conta (CPF + selfie) numa corretora autorizada a operar no Brasil, por exemplo <b>Binance</b>, <b>Mercado Bitcoin</b>, <b>Bitso</b> ou <b>Foxbit</b>. Use sempre o app oficial da loja.</li>
            <li>Deposite em reais pelo <b>Pix</b> (o QR Code é gerado dentro do app da corretora, no seu nome).</li>
            <li>Compre <b>USDT</b> (dólar digital).</li>
            <li>Vá em <b>Sacar / Withdraw → USDT</b>, escolha a rede <b>Solana (SOL)</b>, que é a mais barata, e cole o seu endereço abaixo.</li>
            <li>Em 1 minuto o dinheiro aparece aqui no Vortyx.</li>
          </ol>
          <div className="cartao">
            <div className="pequeno suave" style={{ marginBottom: 8 }}>Seu endereço USDT · rede Solana</div>
            <div className="endereco">{end.sol}</div>
            <button className="botao" style={{ marginTop: 12 }} onClick={() => copiar(end.sol, 'Endereço copiado')}><Icone n="copiar" /> Copiar endereço</button>
            <button className="botao secundario" onClick={() => abrir('receber', USDT_SOL)}>Mostrar QR Code</button>
          </div>
          <div className="cartao aviso pequeno">
            <b>Dica:</b> peça também uns R$ 5 em <b>SOL</b> na primeira vez. É o “gás” que paga as taxas (centavos) quando você enviar ou trocar.
          </div>
        </>
      )}

      {aba === 'tirar' && (
        <>
          <ol className="passos">
            <li>Na corretora, vá em <b>Depositar → USDT → rede Solana</b> e copie o endereço de depósito dela.</li>
            <li>Aqui no Vortyx, toque em <b>Enviar USDT</b> e cole esse endereço.</li>
            <li>Na corretora, venda o USDT por reais.</li>
            <li>Saque por <b>Pix</b> para a sua conta (mesmo CPF).</li>
          </ol>
          <button className="botao" onClick={() => abrir('enviar', USDT_SOL)}><Icone n="enviar" /> Enviar USDT</button>
        </>
      )}

      {aba === 'golpe' && (
        <>
          <div className="cartao perigo">
            <b>É golpe se:</b>
            <ul style={{ margin: '8px 0 0', paddingLeft: 20, lineHeight: 1.6 }}>
              <li>Promete rendimento fixo ou “robô que nunca perde”.</li>
              <li>O Pix vai para CPF/CNPJ de pessoa ou empresa que não é a corretora.</li>
              <li>Pedem suas 12 palavras, senha ou “taxa para liberar o saque”.</li>
              <li>Dizem que “não precisa declarar” ou que “a Receita não vê”.</li>
              <li>O app não está na loja oficial ou chegou por link de WhatsApp.</li>
              <li>Pressa: “só hoje”, “últimas vagas”.</li>
            </ul>
          </div>
          <div className="cartao ok">
            <b>Sinais de serviço sério:</b>
            <ul style={{ margin: '8px 0 0', paddingLeft: 20, lineHeight: 1.6 }}>
              <li>Pede CPF e selfie (KYC) e o Pix sai no nome da empresa.</li>
              <li>Tem CNPJ no Brasil e aparece na lista de autorizadas do Banco Central.</li>
              <li>Deixa você sacar para a sua própria carteira (como o Vortyx).</li>
            </ul>
          </div>
          <div className="cartao pequeno">
            <b>Imposto, sem enrolação:</b> morando no Brasil, cripto em carteira própria ou no exterior <b>se declara</b> no Imposto de Renda (bens e direitos) e o ganho é tributado. O Vortyx protege seu dinheiro de golpe, de banco quebrar e de bloqueio indevido, mas não te tira do imposto. Para morar fora de vez existe a Declaração de Saída Definitiva. Fale com um contador.
          </div>
        </>
      )}
    </div>
  );
}

export function Cartao() {
  const { voltar, abrir } = useApp();
  const [end, setEnd] = useState('');
  const meus = contatos().filter((c) => c.nome.startsWith('💳'));
  return (
    <div className="tela sem-menu">
      <Topo titulo="Cartão para gastar" voltar={voltar} />
      <div className="cartao destaque">
        Cartão (físico ou virtual) só quem emite é empresa autorizada pela Visa/Mastercard. Então o Vortyx funciona como o <b>cofre</b> e o cartão como a <b>carteira do bolso</b>: você recarrega o cartão com USDT quando quiser gastar.
      </div>
      <h2>Qual cartão pedir</h2>
      {[
        { n: 'Bitget Wallet Card', b: 'Mastercard', melhor: true, v: 'Virtual grátis', t: 'Conversão ~1,7%; sem mensalidade', o: 'Melhor custo para começar: sai na hora, entra no Google Pay e Apple Pay.' },
        { n: 'RedotPay', b: 'Visa', v: 'Virtual US$ 10', t: 'Conversão ~1,2%', o: 'Taxa por compra menor; vale a pena se você gasta mais de uns R$ 1.000 por mês.' },
        { n: 'Bybit Card / Binance', b: 'Mastercard', v: 'Depende da corretora', t: 'Conversão 0,9 a 2%', o: 'Bom se você já usa a corretora; exige verificação de identidade completa.' },
      ].map((c) => (
        <div key={c.n} className={'cartao' + (c.melhor ? ' destaque' : '')}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}><b>{c.n}</b><span className="chip">{c.b}</span></div>
          {c.melhor && <div className="verde pequeno" style={{ fontWeight: 700 }}>Recomendado</div>}
          <div className="linha-info"><span className="suave">Cartão virtual</span><span>{c.v}</span></div>
          <div className="linha-info"><span className="suave">Custo</span><span>{c.t}</span></div>
          <div className="pequeno suave" style={{ marginTop: 6 }}>{c.o}</div>
        </div>
      ))}
      <p className="pequeno suave">Funcionam em qualquer maquininha do Brasil por aproximação (celular). Como o cartão é emitido fora do Brasil, não há IOF na fatura, mas existe a taxa de conversão. Lucro ao vender cripto entra no imposto anual de 15% sobre ganhos no exterior. Taxas mudam: confira no app do cartão antes de pedir.</p>
      <h2>Como ligar ao Vortyx</h2>
      <ol className="passos">
        <li>Peça um cartão cripto num app sério (ex.: <b>RedotPay</b>, <b>Bitget Wallet Card</b>, <b>Binance Card</b>). O cartão virtual sai na hora e dá para pôr no Google Pay / Apple Pay.</li>
        <li>No app do cartão, toque em <b>Depositar → USDT → rede Solana</b> e copie o endereço.</li>
        <li>Salve esse endereço aqui embaixo. Na próxima vez é só tocar em <b>Recarregar</b>.</li>
      </ol>
      {meus.map((c) => (
        <div key={c.endereco} className="cartao" style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <Icone n="cartao" cor="var(--ouro)" />
          <div style={{ flex: 1, minWidth: 0 }}><b>{c.nome.replace('💳 ', '')}</b><div className="pequeno suave" style={{ overflow: 'hidden', textOverflow: 'ellipsis' }}>{c.endereco}</div></div>
          <button className="chip ativo" onClick={() => abrir('enviar', { moeda: USDT_SOL, para: c.endereco })}>Recarregar</button>
        </div>
      ))}
      <div className="campo">
        <label>Endereço de recarga do cartão (USDT · Solana)</label>
        <input className="entrada" value={end} onChange={(e) => setEnd(e.target.value)} placeholder="Cole aqui" autoCapitalize="none" />
      </div>
      <button className="botao" disabled={!end.trim()} onClick={() => {
        const nome = prompt('Nome do cartão (ex.: RedotPay):') || 'Meu cartão';
        salvarContatos([...contatos(), { nome: '💳 ' + nome, rede: 'sol', endereco: end.trim() }]);
        setEnd('');
        toast('Cartão salvo');
      }}>Salvar cartão</button>
      <p className="pequeno suave" style={{ marginTop: 14 }}>Deixe no cartão só o que vai gastar no mês. O grosso fica guardado aqui no Vortyx, onde só você tem a chave.</p>
    </div>
  );
}

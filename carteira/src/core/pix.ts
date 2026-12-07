// Pix "BR Code" (padrão EMV do Banco Central): ler o QR de qualquer loja e gerar QR de cobrança

export function crc16(txt: string): string {
  let crc = 0xffff;
  const b = new TextEncoder().encode(txt);
  for (const byte of b) {
    crc ^= byte << 8;
    for (let i = 0; i < 8; i++) crc = crc & 0x8000 ? ((crc << 1) ^ 0x1021) & 0xffff : (crc << 1) & 0xffff;
  }
  return crc.toString(16).toUpperCase().padStart(4, '0');
}

function tlv(s: string): Record<string, string> {
  const o: Record<string, string> = {};
  let i = 0;
  while (i + 4 <= s.length) {
    const id = s.slice(i, i + 2);
    const n = parseInt(s.slice(i + 2, i + 4), 10);
    if (Number.isNaN(n)) break;
    o[id] = s.slice(i + 4, i + 4 + n);
    i += 4 + n;
  }
  return o;
}

export interface CobrancaPix {
  bruto: string;
  chave?: string;
  url?: string; // QR dinâmico: o valor fica no banco da loja
  dinamico: boolean;
  valor?: number;
  nome: string;
  cidade: string;
  mcc: string;
  txid?: string;
  descricao?: string;
  crcOk: boolean;
}

export function lerPix(codigo: string): CobrancaPix {
  const s = codigo.trim();
  if (!s.startsWith('000201')) throw new Error('Esse QR não é um Pix');
  const t = tlv(s);
  const conta = tlv(t['26'] || '');
  if (!(conta['00'] || '').toLowerCase().includes('br.gov.bcb.pix')) throw new Error('Esse QR não é um Pix');
  const extra = tlv(t['62'] || '');
  const semCrc = s.slice(0, -4);
  return {
    bruto: s,
    chave: conta['01'],
    url: conta['25'],
    descricao: conta['02'],
    dinamico: t['01'] === '12' || !!conta['25'],
    valor: t['54'] ? Number(t['54']) : undefined,
    nome: (t['59'] || 'Recebedor').trim(),
    cidade: (t['60'] || '').trim(),
    mcc: t['52'] || '0000',
    txid: extra['05'] && extra['05'] !== '***' ? extra['05'] : undefined,
    crcOk: s.slice(-8, -4) === '6304' && crc16(semCrc) === s.slice(-4).toUpperCase(),
  };
}

const campo = (id: string, v: string) => id + String(v.length).padStart(2, '0') + v;

const limpa = (t: string, max: number) =>
  t.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9 .\-]/g, '').toUpperCase().slice(0, max).trim();

export function gerarPix(o: { chave: string; nome: string; cidade: string; valor?: number; txid?: string; descricao?: string; mcc?: string }): string {
  const conta = campo('00', 'br.gov.bcb.pix') + campo('01', o.chave.trim()) + (o.descricao ? campo('02', o.descricao.slice(0, 40)) : '');
  let p = campo('00', '01') + campo('26', conta) + campo('52', o.mcc || '0000') + campo('53', '986');
  if (o.valor && o.valor > 0) p += campo('54', o.valor.toFixed(2));
  p += campo('58', 'BR') + campo('59', limpa(o.nome, 25) || 'RECEBEDOR') + campo('60', limpa(o.cidade, 15) || 'BRASIL');
  p += campo('62', campo('05', (o.txid || '***').replace(/[^A-Za-z0-9]/g, '').slice(0, 25) || '***'));
  p += '6304';
  return p + crc16(p);
}

// Categoria pela atividade da loja (código MCC do QR) e pelo nome
export function categoria(mcc: string, nome: string): string {
  const n = nome.toUpperCase();
  if (['5541', '5542', '5983'].includes(mcc) || /POSTO|AUTO ?POSTO|COMBUST|SHELL|IPIRANGA|PETROBRAS|\bBR\b|ALE /.test(n)) return 'Combustível';
  if (['5912', '5122', '8011', '8021', '8062', '8099'].includes(mcc) || /FARMA|DROGA|PAGUE ?MENOS|RAIA|PANVEL|CLINICA|HOSPITAL|LABORAT/.test(n)) return 'Saúde';
  if (['5411', '5412', '5422', '5441', '5451', '5462', '5499'].includes(mcc) || /MERCAD|ATACAD|ASSAI|CARREFOUR|PADARIA|HORTI|ACOUGUE|SUPER/.test(n)) return 'Mercado';
  if (['5812', '5813', '5814'].includes(mcc) || /RESTAUR|LANCH|BAR |PIZZ|BURGER|IFOOD|CAFE|SORVET|ACAI/.test(n)) return 'Comida fora';
  if (['4111', '4121', '4131', '4789'].includes(mcc) || /UBER|99 |TAXI|ONIBUS|METRO|PEDAGIO|ESTACION/.test(n)) return 'Transporte';
  if (['4900', '4814', '4899'].includes(mcc) || /ENERGIA|LUZ|AGUA|SANEAM|TELEFON|INTERNET|CLARO|VIVO|TIM |OI /.test(n)) return 'Contas da casa';
  if (/ESCOLA|CURSO|FACULD|LIVRAR/.test(n) || ['8211', '8220', '8299', '5942'].includes(mcc)) return 'Educação';
  if (/LOJA|MAGAZ|SHOP|MODA|CALCAD|ROUPA/.test(n) || mcc.startsWith('56')) return 'Compras';
  return 'Outros';
}

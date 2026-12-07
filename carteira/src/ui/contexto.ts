import { createContext, useContext } from 'react';
import type { Sessao } from '../core/cofre';
import type { Chaves } from '../core/keys';
import type { Enderecos, Posicao } from '../core/carteira';

export type Aba = 'inicio' | 'mercado' | 'trocar' | 'noticias' | 'mais';
export interface Sub { tela: string; dados?: unknown }

export interface Ctx {
  sessao: Sessao;
  chaves: Chaves;
  end: Enderecos;
  posicoes: Posicao[] | null;
  dolar: number;
  atualizando: boolean;
  falhas: number;
  carregar: () => Promise<void>;
  esconder: boolean;
  setEsconder: (v: boolean) => void;
  abrir: (tela: string, dados?: unknown) => void;
  voltar: () => void;
  irAba: (a: Aba) => void;
  bloquear: () => void;
  confirmar: (titulo: string) => Promise<boolean>;
}

export const Contexto = createContext<Ctx>(null as unknown as Ctx);
export const useApp = () => useContext(Contexto);

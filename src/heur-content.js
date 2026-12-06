// 内容脚本用的本地规则：帖子一出现就能先给一个分数，不用等后台
import { heuristicScore } from "./heuristic.js";
globalThis.XAI_HEUR = heuristicScore;

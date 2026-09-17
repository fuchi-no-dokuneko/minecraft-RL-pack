# Learning and provenance / 學習與來源 / 学习与来源

EN: `CastleEnv.step` returns repeatable game facts in `info`. Its production collectors attach world, incarnation, episode, job, request, snapshot, tick range and event cursor from the completed server response. Use `collect_step(env, action)` for direct sampling or `WorldVectorEnv` for workers. `transition_metadata()` and `last_transition` expose the same operation independently of the current world after Reset.

繁體：`CastleEnv.step`的info包含可重放遊戲事實。正式採樣器從完成回覆附加世界、程序世代、回合、工作、請求、快照、tick及事件游標。直接採樣使用`collect_step`，多程序使用`WorldVectorEnv`。`transition_metadata()`及`last_transition`保留該操作，不會改成Reset後的新回合。

简体：Gym info保存可重放游戏事实；正式采样器从完成回复附加真实身份。直接采样用`collect_step`，多进程用`WorldVectorEnv`。操作元数据不随自动Reset改成下一回合。

EN: `ProvenanceCallback` attaches metadata before SB3 insertion. DQN stores it in `TaggedReplayBuffer`; PPO stores it in `TaggedRolloutBuffer`. Loaded adapters retain these buffer classes. Custom REINFORCE samples with `collect_step` and retains its last batch metadata. The callback optionally writes all transition metadata to JSONL. A failed step clears the last transition and raises; no callback or buffer insertion occurs.

繁體：callback在SB3寫入前附加來源；DQN及PPO分別保存經驗池及軌跡身份，載入adapter保留該配置。自訂模型使用相同採樣並保留末批身份，可選JSONL保存完整採樣紀錄。失敗Step清除舊轉移並拋錯，不加入經驗池。

简体：DQN与PPO缓冲区保存身份；自定义模型使用相同采样。失败Step清除旧转移并抛错，不写入缓冲区。

EN: This split applies to training, deployment and capacity sampling. No checker-only wrapper, skipped determinism flag or library patch is used. Gym's comparison of full info is documented in the [official checker](https://gymnasium.farama.org/_modules/gymnasium/utils/env_checker/). Native evidence and limitations: [collector results](collector-results.md).

繁體：此分工用於訓練、部署及容量採樣；未修改檢查器或跳過確定性檢查。原生證據及限制見結果文件。

简体：此分工用于训练、部署及容量采样，没有跳过确定性检查。证据及限制见结果文件。

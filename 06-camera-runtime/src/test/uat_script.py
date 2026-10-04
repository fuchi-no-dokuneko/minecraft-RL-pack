def scenes():
    return [
      ('overview',10,[(0,4,'Minecraft RL｜十五項缺陷修正 UAT\n原生遊戲實錄；第05點依指示不改'),
        (4,10,'07｜城堡原點移至 (32,80,32)，材料換成橡木\n實測結構 1,985 格；世界與計分區同步平移')]),
      ('gateway',6,[(0,6,'07｜設定已作用於原生世界\nAPI 確認：地基六層、PLAY 設定30 tick/s、randomTickSpeed 0')]),
      ('shield',12,[(0,3.5,'16｜主手鐵劍＋副手盾：使用前（tick 1）'),
        (3.8,12,'16｜OFF_HAND 使用後舉盾（tick 11）\nblocking=true；主手鐵劍仍保留')]),
      ('transfer',13,[(0,3,'01｜左／中／右靈魂石餘額：1／2147483646／1'),
        (3.5,7.4,'01｜兩筆各轉1：NO_CAPACITY\n整批拒絕，三人餘額與 tick 均不變'),
        (7.5,13,'01｜右方單筆轉1成功（tick 1）\n左／中／右餘額：1／2147483647／0，沒有溢位')]),
      ('state2',17,[(0,3.1,'02｜凍結 tick 0；準備讀取歷史快照'),
        (3.6,7.4,'02｜移動 Step(10)；歷史快照仍回 tick 0\n目前世界保持 tick 10，沒有倒退'),
        (7.5,11.5,'02｜要求尚未就緒的 blocks：拒絕觀測\n實際仍推進1 tick；discard，沒有 reward'),
        (11.5,17,'09｜ReleaseEnvironment(INVALID)：CONFIG_INVALID\n原有 PLAY 模式保留；隨後合法凍結')]),
      ('natural2',10,[(0,5,'06｜夜間自然生成女巫：庫存各1瓶（錄影調亮）\n下一補給 = 出生 tick ＋1200'),
        (5,10,'06｜再推進10 tick：仍各1瓶\n補給起點正確，沒有連續追補')]),
      ('target',7,[(0,2.6,'07｜更換 inline 模板與目標區：鑽石測試夾具'),
        (2.6,7,'07｜Step(20) 在第7 tick 抵達新目標\nSUCCESS / terminated=true / actual_ticks=7')])]

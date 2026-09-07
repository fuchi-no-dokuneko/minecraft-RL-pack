package lab.minecraft;

import java.util.*;

public final class ActorData {
    public String actor_id=UUID.randomUUID().toString();
    public String species_id="sentinel", variant_id="base", faction="red";
    public String controller="RL", lease="", parent_id="", source="scenario";
    public String login_account="", equipment_id="";
    public String training_slot="";
    public List<String> parents=new ArrayList<>();
    public List<String> abilities=new ArrayList<>(List.of("shoot","summon","resurrect","region","breed"));
    public long lineage_seed=0;
    public long sequence=0, birth_tick=0, expiry_tick=-1, mature_tick=0;
    public long shoot_ready=0, ability_ready=0, lease_deadline=0;
    public int ammo=20, durability=100, resources=10, revivals=0;
    public boolean mature=true;
}

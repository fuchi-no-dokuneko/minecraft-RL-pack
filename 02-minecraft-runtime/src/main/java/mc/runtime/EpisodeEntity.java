package mc.runtime;

public interface EpisodeEntity {
    String resetEpisode();
    void resetEpisode(String episode);
    boolean loadedFromSave();
}

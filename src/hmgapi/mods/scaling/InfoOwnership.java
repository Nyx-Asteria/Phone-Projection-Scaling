package hmgapi.mods.scaling;

/** Conservative compatibility gate; both old and reconstructed Ultra can own INFO. */
public final class InfoOwnership {
    private InfoOwnership() {}
    public interface EnabledMods {
        boolean enabled(String id) throws Exception;
    }
    public static boolean hasOwner(EnabledMods mods) throws Exception {
        return mods.enabled("carplay-ultra-lite-k5") || mods.enabled("nyx-carplay-ultra");
    }
}

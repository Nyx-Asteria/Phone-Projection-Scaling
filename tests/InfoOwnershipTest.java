import hmgapi.mods.scaling.InfoOwnership;
import java.util.HashMap;
import java.util.Map;

public final class InfoOwnershipTest {
    public static void main(String[] args) throws Exception {
        final Map<String,Boolean> enabled = new HashMap<String,Boolean>();
        InfoOwnership.EnabledMods snapshot = new InfoOwnership.EnabledMods() {
            public boolean enabled(String id) { return Boolean.TRUE.equals(enabled.get(id)); }
        };
        for (int i=0;i<9;i++) {
            enabled.clear();
            int legacy=i/3, ncpu=i%3;
            if (legacy!=0) enabled.put("carplay-ultra-lite-k5",legacy==2);
            if (ncpu!=0) enabled.put("nyx-carplay-ultra",ncpu==2);
            enabled.put("nyx-wireless-projection",true);
            if (InfoOwnership.hasOwner(snapshot)!=(legacy==2||ncpu==2))
                throw new AssertionError("ownership "+i);
        }
        try {
            InfoOwnership.hasOwner(new InfoOwnership.EnabledMods() {
                public boolean enabled(String id) throws Exception { throw new java.io.IOException("unknown state"); }
            });
            throw new AssertionError("unreadable state did not propagate");
        } catch (java.io.IOException expected) {}
    }
}

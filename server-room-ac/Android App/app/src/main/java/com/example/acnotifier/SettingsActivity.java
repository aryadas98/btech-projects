package com.example.acnotifier;

import android.content.SharedPreferences;
import android.os.Bundle;
import android.preference.EditTextPreference;
import android.preference.Preference;
import android.preference.PreferenceFragment;
import android.preference.PreferenceManager;
import android.util.Log;
import android.view.MenuItem;

import com.google.firebase.database.DataSnapshot;
import com.google.firebase.database.DatabaseError;
import com.google.firebase.database.DatabaseReference;
import com.google.firebase.database.FirebaseDatabase;
import com.google.firebase.database.ValueEventListener;

public class SettingsActivity extends AppCompatPreferenceActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getSupportActionBar().setDisplayHomeAsUpEnabled(true);
        getSupportActionBar().setTitle("Settings");

        // load settings fragment
        getFragmentManager().beginTransaction().replace(android.R.id.content, new MainPreferenceFragment()).commit();
    }

    public static class MainPreferenceFragment extends PreferenceFragment {
        EditTextPreference thres, update_delay, notif_delay;

        FirebaseDatabase database;
        DatabaseReference fire_notif_delay, fire_update_delay, fire_thres;

        SharedPreferences settings;
        SharedPreferences.Editor settings_editor;

        @Override
        public void onCreate(final Bundle savedInstanceState) {
            super.onCreate(savedInstanceState);
            addPreferencesFromResource(R.xml.pref_main);

            thres = (EditTextPreference)findPreference("thres");
            update_delay = (EditTextPreference)findPreference("update_delay");
            notif_delay = (EditTextPreference)findPreference("notif_delay");

            settings = PreferenceManager.getDefaultSharedPreferences(getActivity());
            settings_editor = settings.edit();

            bindPreferenceDefaultToValue(thres);
            bindPreferenceDefaultToValue(update_delay);
            bindPreferenceDefaultToValue(notif_delay);

            database = FirebaseDatabase.getInstance();

            fire_notif_delay = database.getReference("NOTIF_DELAY");
            fire_update_delay = database.getReference("UPDATE_DELAY");
            fire_thres = database.getReference("THRES");

            fire_notif_delay.addValueEventListener(new ValueEventListener() {
                @Override
                public void onDataChange(DataSnapshot dataSnapshot) {
                    // This method is called once with the initial value and again
                    // whenever data at this location is updated.
                    Integer val_notif_delay = dataSnapshot.getValue(Integer.class)/1000;
                    settings_editor.putString("notif_delay",val_notif_delay.toString());
                    settings_editor.commit();
                    notif_delay.setText(val_notif_delay.toString());
                    Log.d("mytag", "Value is: " + val_notif_delay);
                }

                @Override
                public void onCancelled(DatabaseError error) {
                    // Failed to read value
                    Log.w("mytag", "Failed to read value.", error.toException());
                }
            });

            fire_update_delay.addValueEventListener(new ValueEventListener() {
                @Override
                public void onDataChange(DataSnapshot dataSnapshot) {
                    // This method is called once with the initial value and again
                    // whenever data at this location is updated.
                    Integer val_update_delay = dataSnapshot.getValue(Integer.class)/1000;
                    settings_editor.putString("update_delay",val_update_delay.toString());
                    settings_editor.commit();
                    update_delay.setText(val_update_delay.toString());
                    Log.d("mytag", "Value is: " + val_update_delay);
                }

                @Override
                public void onCancelled(DatabaseError error) {
                    // Failed to read value
                    Log.w("mytag", "Failed to read value.", error.toException());
                }
            });

            fire_thres.addValueEventListener(new ValueEventListener() {
                @Override
                public void onDataChange(DataSnapshot dataSnapshot) {
                    // This method is called once with the initial value and again
                    // whenever data at this location is updated.
                    Integer val_thres = dataSnapshot.getValue(Integer.class);
                    settings_editor.putString("thres",val_thres.toString());
                    settings_editor.commit();
                    thres.setText(val_thres.toString());
                    Log.d("mytag", "Value is: " + val_thres);
                }

                @Override
                public void onCancelled(DatabaseError error) {
                    // Failed to read value
                    Log.w("mytag", "Failed to read value.", error.toException());
                }
            });
        }
    }

    private static void bindPreferenceDefaultToValue(Preference preference) {
        preference.setOnPreferenceChangeListener(sBindPreferenceSummaryToValueListener);

        sBindPreferenceSummaryToValueListener.onPreferenceChange(preference,
                PreferenceManager
                        .getDefaultSharedPreferences(preference.getContext())
                        .getString(preference.getKey(), ""));
    }

    private static Preference.OnPreferenceChangeListener sBindPreferenceSummaryToValueListener = new Preference.OnPreferenceChangeListener() {
        @Override
        public boolean onPreferenceChange(Preference preference, Object newValue) {
            String key = preference.getKey();
            Integer val;

            try {
                val = Integer.valueOf(newValue.toString());
            } catch (Exception e) {
                return true;
            }

            FirebaseDatabase database = FirebaseDatabase.getInstance();

            DatabaseReference fire_notif_delay = database.getReference("NOTIF_DELAY");
            DatabaseReference fire_update_delay = database.getReference("UPDATE_DELAY");
            DatabaseReference fire_thres = database.getReference("THRES");

            switch(key) {
                case "notif_delay":
                    if (val < 600) val = 600;
                    if (val > 3600) val = 3600;
                    val*=1000;
                    fire_notif_delay.setValue(val);
                    break;

                case "update_delay":
                    if (val < 10) val = 10;
                    if (val > 300) val = 300;
                    val*=1000;
                    fire_update_delay.setValue(val);
                    break;

                case "thres":
                    if (val < 0) val = 0;
                    if (val > 100) val = 100;
                    fire_thres.setValue(val);
                    break;
            }

            return true;
        }
    };

    @Override
    public boolean onOptionsItemSelected(MenuItem item) {
        int id = item.getItemId();

        if (id == android.R.id.home) {
            onBackPressed();
            return true;
        }

        return super.onOptionsItemSelected(item);
    }
}

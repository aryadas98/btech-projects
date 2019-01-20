package com.example.acnotifier;

import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import android.support.annotation.NonNull;
import android.support.v4.content.ContextCompat;
import android.support.v7.app.AppCompatActivity;
import android.util.Log;
import android.view.Menu;
import android.view.MenuInflater;
import android.view.MenuItem;
import android.widget.TextView;
import android.widget.Toast;

import com.google.android.gms.tasks.OnCompleteListener;
import com.google.android.gms.tasks.Task;
import com.google.firebase.FirebaseApp;
import com.google.firebase.database.DataSnapshot;
import com.google.firebase.database.DatabaseError;
import com.google.firebase.database.DatabaseReference;
import com.google.firebase.database.FirebaseDatabase;
import com.google.firebase.database.ValueEventListener;
import com.google.firebase.messaging.FirebaseMessaging;

import java.text.DateFormat;
import java.util.Date;

public class MainActivity extends AppCompatActivity {
    TextView temp, ac_on,status,datetime;

    //myRef.setValue("Hello, World!");

    FirebaseDatabase database;
    DatabaseReference fire_temp;
    DatabaseReference fire_status;
    DatabaseReference fire_ac_on;
    DatabaseReference fire_notif_delay;
    DatabaseReference fire_update_delay;
    DatabaseReference fire_thres;

    Context context;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        setTitle("Server Room AC");

        temp = findViewById(R.id.temp);
        ac_on = findViewById(R.id.ac_on);
        status = findViewById(R.id.status);
        datetime = findViewById(R.id.datetime);

        FirebaseApp.initializeApp(this);
        database = FirebaseDatabase.getInstance();
        fire_temp = database.getReference("temp");
        fire_status = database.getReference("status");
        fire_ac_on = database.getReference("ac_on");

        context = this;

        FirebaseMessaging.getInstance().subscribeToTopic("ac_status")
                .addOnCompleteListener(new OnCompleteListener<Void>() {
                    @Override
                    public void onComplete(@NonNull Task<Void> task) {
                        String msg = "Subscribed to ac_status";
                        if (!task.isSuccessful()) {
                            msg = "Couldn't subscribe";
                        }
                        Log.d("mytag", msg);
                    }
                });

        // Read from the database
        fire_temp.addValueEventListener(new ValueEventListener() {
            @Override
            public void onDataChange(DataSnapshot dataSnapshot) {
                // This method is called once with the initial value and again
                // whenever data at this location is updated.
                int val_temp = dataSnapshot.getValue(Integer.class);
                temp.setText(val_temp+"°C");
                datetime.setText("Last modified on "+ DateFormat.getDateTimeInstance().format(new Date()));
                Log.d("mytag", "Value is: " + val_temp);
            }

            @Override
            public void onCancelled(DatabaseError error) {
                // Failed to read value
                Log.w("mytag", "Failed to read value.", error.toException());
                Toast.makeText(context,"Could not fetch temperature",Toast.LENGTH_LONG).show();
            }
        });


        fire_ac_on.addValueEventListener(new ValueEventListener() {
            @Override
            public void onDataChange(DataSnapshot dataSnapshot) {
                // This method is called once with the initial value and again
                // whenever data at this location is updated.
                boolean val_ac_on = dataSnapshot.getValue(Boolean.class);
                if (val_ac_on)
                    ac_on.setTextColor(ContextCompat.getColor(context,android.R.color.holo_blue_dark));
                else
                    ac_on.setTextColor(ContextCompat.getColor(context,android.R.color.tertiary_text_light));
                ac_on.setText(val_ac_on?"AC: ON":"AC: OFF");
                datetime.setText("Last modified on "+ DateFormat.getDateTimeInstance().format(new Date()));
                Log.d("mytag", "Value is: " + val_ac_on);
            }

            @Override
            public void onCancelled(DatabaseError error) {
                // Failed to read value
                Log.w("mytag", "Failed to read value.", error.toException());
                Toast.makeText(context,"Could not fetch ac status",Toast.LENGTH_SHORT).show();
            }
        });

        fire_status.addValueEventListener(new ValueEventListener() {
            @Override
            public void onDataChange(DataSnapshot dataSnapshot) {
                // This method is called once with the initial value and again
                // whenever data at this location is updated.
                boolean val_status = dataSnapshot.getValue(Boolean.class);
                if (!val_status) {
                    status.setTextColor(ContextCompat.getColor(context,android.R.color.holo_red_light));
                    status.setText("HIGH TEMP");
                    temp.setTextColor(ContextCompat.getColor(context,android.R.color.holo_red_light));
                } else {
                    status.setTextColor(ContextCompat.getColor(context,android.R.color.tertiary_text_light));
                    status.setText("OK");
                    temp.setTextColor(ContextCompat.getColor(context,android.R.color.holo_green_dark));
                }
                datetime.setText("Last modified on "+ DateFormat.getDateTimeInstance().format(new Date()));
                Log.d("mytag", "Value is: " + val_status);
            }

            @Override
            public void onCancelled(DatabaseError error) {
                // Failed to read value
                Log.w("mytag", "Failed to read value.", error.toException());
                Toast.makeText(context,"Could not fetch status",Toast.LENGTH_SHORT).show();
            }
        });
    }

    public boolean onCreateOptionsMenu(Menu menu) {
        MenuInflater inflater = getMenuInflater();
        inflater.inflate(R.menu.menu, menu);
        return true;
    }

    @Override
    public boolean onOptionsItemSelected(MenuItem item) {
        int id = item.getItemId();

        if (id == R.id.action_settings) {
            // launch settings activity
            startActivity(new Intent(MainActivity.this, SettingsActivity.class));
            return true;
        }

        return super.onOptionsItemSelected(item);
    }
}

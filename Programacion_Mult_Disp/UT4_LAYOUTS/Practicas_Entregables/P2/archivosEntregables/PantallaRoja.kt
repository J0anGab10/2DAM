package com.jggc.holamundo

import android.content.Intent
import android.os.Bundle
import android.text.style.BackgroundColorSpan
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import com.jggc.holamundo.ui.theme.PracticaLayoutComposeJGGCTheme

class PantallaRoja : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            PracticaLayoutComposeJGGCTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    Greeting3(
                        name = "Android",
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
        }
    }
}

@Composable
fun Greeting3(name: String, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier
            .fillMaxWidth()
            .background(Color.LightGray)
    ) {
        val context = LocalContext.current
        Text(
            text = "PantallaRoja - JGGC",
            textAlign = TextAlign.Center,
            modifier = Modifier
                .fillMaxWidth()
                .padding(15.dp)
                .clickable { val intent = Intent(context, PantallaAzul::class.java)
                    context.startActivity(intent) }
        )

        Row(
            modifier = Modifier
                .weight(1f)
        ) {
            Box(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxSize()
                    .background(Color.White)
            )
            Box(
                modifier = Modifier
                    .weight(1f)
                    .background(Color.Red)
                    .fillMaxSize()
            )
            Box(
                modifier = Modifier
                    .weight(1f)
                    .background(Color.White)
                    .fillMaxSize()
            )
        }

        Row(
            modifier = Modifier
                .weight(1f)
        ) {
            Box(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxSize()
                    .background(Color.Red)
            )
            Box(
                modifier = Modifier
                    .weight(1f)
                    .background(Color.White)
                    .fillMaxSize()
            )
            Box(
                modifier = Modifier
                    .weight(1f)
                    .background(Color.Red)
                    .fillMaxSize()
            )
        }
    }

}

@Preview(showBackground = true)
@Composable
fun GreetingPreview3() {
    PracticaLayoutComposeJGGCTheme {
        Greeting3("Android")
    }
}
package org.ai4reach
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import android.speech.tts.TextToSpeech
import java.util.Locale

class MainActivity : AppCompatActivity(), TextToSpeech.OnInitListener {
    private lateinit var tts: TextToSpeech
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // Note: layout not included in this scaffold
        tts = TextToSpeech(this, this)
        val advice = "If fever lasts more than 3 days, visit your nearest clinic."
        // You would normally call speak(advice) after TTS init
    }
    override fun onInit(status: Int) {
        if (status == TextToSpeech.SUCCESS) {
            tts.language = Locale("en", "IN")
        }
    }
    private fun speak(text: String) {
        tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "AI4REACH_ID")
    }
    override fun onDestroy() {
        tts.shutdown()
        super.onDestroy()
    }
}

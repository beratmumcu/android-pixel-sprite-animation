package dev.samples.pixelsprite

import android.app.Activity
import android.graphics.drawable.AnimationDrawable
import android.os.Bundle
import android.widget.ImageView

class MainActivity : Activity() {
    private lateinit var animation: AnimationDrawable

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val sprite = ImageView(this).apply {
            scaleType = ImageView.ScaleType.FIT_CENTER
            contentDescription = "A blinking pixel robot"
            setBackgroundColor(0xffe9edf0.toInt())
            val inset = (48 * resources.displayMetrics.density).toInt()
            setPadding(inset, inset, inset, inset)
            setImageResource(R.drawable.robot_idle)
        }
        animation = sprite.drawable as AnimationDrawable
        setContentView(sprite)
    }

    override fun onStart() {
        super.onStart()
        animation.start()
    }

    override fun onStop() {
        animation.stop()
        super.onStop()
    }
}

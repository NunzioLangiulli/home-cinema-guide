"""Words on the screen of the test clips: up to four short rows, each with a label in front.

Read from a sofa, on a TV that may be small: large letters, so one thing per row. LOOK or LISTEN says where, GOOD what you should find,
IF NOT what to change first, NORMAL what may look wrong and is not. An empty label continues the row above.
The reasons are on the pages in wiki/tests/, which the QR code of each clip opens. {0} is a name given by the clip.
"""

MATCH = [("IF NOT", "Uneven steps: turn on the frame rate match, in box and player."),
         ("", "As smooth as live TV: turn off motion smoothing.")]
SAME = "Does {0} look like this? "

TEXTS = {
    # 0-start-here, in the order of the ten steps
    "sdr-no-badge": [
        ("LOOK", "For an HDR logo when this video starts, then when 0.2 starts."),
        ("GOOD", "No logo here, but one in 0.2. This video is normal (SDR)."),
        ("IF NOT", "A logo here, or in neither: the box turns all into HDR."),
        ("", "In the box, set the dynamic range to Match content.")],
    "hdr-on": [
        ("LOOK", "Read the big words from your sofa, not from close up."),
        ("GOOD", "You read HDR ON, and the TV showed its HDR logo."),
        ("IF NOT", "NOT HDR: the TV takes this HDR video for a normal one."),
        ("", "Turn on HDR in the box, and enhanced HDMI in the TV.")],
    "pixel-exact-2160p": [
        ("LOOK", "Read the big words from your sofa, not from close up."),
        ("GOOD", "You read 4K OK: every pixel reaches the screen untouched."),
        ("IF NOT", "NOT 4K: set the box to 2160p, and the picture size of the TV"),
        ("", "to Just Scan or Original. Then lower Sharpness.")],
    "black-words": [
        ("LOOK", "In a dark room, read the words in the black."),
        ("GOOD", "You read 4 %, maybe 2 % too, and nothing below them."),
        ("IF NOT", "4 % is missing: raise Brightness (or Black level)."),
        ("", "You read BLACK TOO HIGH: lower it.")],
    "white-words": [
        ("LOOK", "Read the words in the white box."),
        ("GOOD", "You read all three: 92 %, 95 % and 98 %."),
        ("IF NOT", "One is missing: lower Contrast until it comes back."),
        ("", "More are missing: first set the HDMI black level to Auto.")],
    "pan-24": [("LOOK", "Follow a lamp post with your eyes."), ("GOOD", "Small steps, all equal. This is how film looks."), *MATCH],
    "pan-25": [("LOOK", "Follow a lamp post with your eyes."), ("GOOD", "Small steps, all equal, as in the film test before."), *MATCH],
    "noise-reduction-24": [
        ("LOOK", "Go close. The words are made of moving grain: don't pause."),
        ("GOOD", "You read both SOFT and STRONG."),
        ("IF NOT", "SOFT is faint or missing: turn off Noise reduction"),
        ("", "and MPEG noise reduction.")],
    "constant-center": [
        ("LOOK", "At the box in the middle, while the scene around it changes."),
        ("GOOD", "The box always looks the same."),
        ("IF NOT", "It gets lighter or darker: turn off, one by one, AI Picture,"),
        ("", "Dynamic contrast, Energy saving and the light sensor.")],
    "local-dimming-hdr": [
        ("LOOK", "At the word STARS, while the square passes below it."),
        ("GOOD", "You always read STARS, and the square has little glow."),
        ("IF NOT", "STARS vanishes, or the glow is large: try another level."),
        ("NORMAL", "OLED, or no Local dimming in the menu: skip this step.")],
    "quiet-and-loud": [
        ("LISTEN", "First set the volume: you should just hear the noise."),
        ("GOOD", "Then each of the eight steps is clearly louder."),
        ("IF NOT", "6, 7 and 8 sound alike: turn off Night mode, Auto volume,"),
        ("", "Volume leveling and AI sound.")],

    # 2-hdr
    "hdr10-levels": [
        ("LOOK", "In a dark room, at the numbered squares, then at the strip."),
        ("GOOD", "You see the dark squares from 0.5 up."),
        ("NORMAL", "Some bars melt into the bright strip: they are beyond"),
        ("", "what your TV can show.")],
    "hdr10-bits": [
        ("LOOK", "In a dark room, at the two strips. Then read the faint words."),
        ("GOOD", "Smooth above, steps below. You read 10 BITS twice."),
        ("IF NOT", "Steps in both strips, or 10 BITS only once: 8 bits arrive."),
        ("", "In the box, set the color format to Automatic or 10 bits.")],
    "hdr10-says-1000-nits": [
        ("LOOK", "Play this file, then 2.4: same picture, different label."),
        ("MEANS", "2.4 is darker: your TV reads the label."),
        ("", "No difference: your TV ignores the label."),
        ("NORMAL", "Both. There is nothing to fix.")],
    "hdr10-says-10000-nits": [
        ("LOOK", "Play 2.3, then this file: same picture, different label."),
        ("MEANS", "This one is darker: your TV reads the label."),
        ("", "No difference: your TV ignores the label."),
        ("NORMAL", "Both. There is nothing to fix.")],
    "hdr10plus-hidden-text": [
        ("LOOK", "At the black area, for ten seconds."),
        ("GOOD", "HDR10+ OK lights up for 3 seconds, every 6: it really works."),
        ("NORMAL", "Nothing lights up, if your TV has no HDR10+ (LG, Sony)."),
        ("", "You still get plain HDR10.")],
    "a-b": [
        ("LOOK", "At the brightness, when the letter at the top changes."),
        ("GOOD", "The brightness jumps: your TV follows the {0} data."),
        ("NORMAL", "No jump, if your TV has no {0}."),
        ("", "You still get plain HDR10.")],
    "dolby-vision-8.1-hidden-text": [
        ("LOOK", "Read the big words."),
        ("GOOD", "DOLBY VISION OK, in green: Dolby Vision really works."),
        ("NORMAL", "HDR10 ONLY, in white, if your TV has no Dolby Vision."),
        ("IF NOT", "Your TV has it: turn on the enhanced HDMI format.")],
    "dolby-vision-5-colors": [
        ("LOOK", "At the colored patches, and for green words below them."),
        ("GOOD", "DOLBY VISION OK. Skin, blue, green, red, yellow, gray."),
        ("IF NOT", "Purple and green patches, no words: not decoded."),
        ("", "That is normal if your TV has no Dolby Vision.")],
    "hlg-levels": [
        ("LOOK", "For the HDR or HLG logo, then at the steps."),
        ("GOOD", "The logo appears. Every step is brighter, none has a color."),
        ("IF NOT", "No logo: turn on the enhanced HDMI format in the TV,"),
        ("", "and allow HLG in the box.")],

    # 3-codecs
    "codec-10": [
        ("LOOK", "At the white block that crosses the screen, and at the sky."),
        ("GOOD", "The block moves in equal steps: this format works."),
        ("IF NOT", "Black screen, or the block stops and leaps: it doesn't work."),
        ("", "Wide bands in the sky: 8 bits, or the processing of the TV.")],
    "codec-8": [
        ("LOOK", "At the white block that crosses the screen."),
        ("GOOD", "The block moves in equal steps: this format works."),
        ("IF NOT", "Black screen, or the block stops and leaps: it doesn't work."),
        ("NORMAL", "A few bands in the sky: this file has only 8 bits.")],
    "codec-60": [
        ("LOOK", "At the white block, and at the gray box in the sky."),
        ("GOOD", "The block runs smoothly, and the gray box is empty."),
        ("IF NOT", "You read LOST FRAMES in the box: the player drops pictures."),
        ("", "Black screen: this format does not work here.")],
    "av1-film-grain-4k24": [
        ("LOOK", "At the gray box. Is there moving sand in it?"),
        ("GOOD", "You read FILM GRAIN in the sand: the player draws the grain."),
        ("IF NOT", "An even gray: the player skips the grain of the film."),
        ("", "No setting changes that. Try another player.")],
    "heavy": [
        ("LOOK", "At the four white blocks."),
        ("GOOD", "Equal steps: your TV or box copes with this much data."),
        ("IF NOT", "They stop and leap: chip, USB stick or network are too slow."),
        ("", "Copy the file into the box, or try the lighter one.")],

    # 4-motion
    "motion": [
        ("LOOK", "At the fence: the lower strip slides behind its posts."),
        ("GOOD", "The edges around the posts are clean."),
        ("IF NOT", "Broken or trembling edges: motion smoothing is on. For films,"),
        ("", "turn it off (TruMotion, Picture Clarity, Motionflow).")],
    "motion-60": [
        ("LOOK", "At the gray box at the top, then at the fence."),
        ("GOOD", "The box is empty, and the edges around the posts are clean."),
        ("IF NOT", "You read LOST FRAMES: the player drops pictures."),
        ("", "Broken edges: motion smoothing is on.")],
    "pan-23.976-long": [
        ("LOOK", "Follow the lamp posts for a whole minute."),
        ("GOOD", "Small steps, all equal."),
        ("NORMAL", "One single hitch every 40 seconds or so."),
        ("IF NOT", "Two hitches a second: turn on the frame rate match.")],
    "fault-1": [  # {0}: the clip to compare with
        ("SEE", "24 pictures in 60 Hz: one long step, one short, and so on."),
        ("SAME?", SAME + "Turn on the frame rate match,"),
        ("", "in the box and in the player."),
        ("NORMAL", "It looks even here: your TV repairs this fault.")],
    "fault-2": [
        ("SEE", "25 pictures in 60 Hz: a small jolt, five times a second."),
        ("SAME?", SAME + "Turn on the frame rate match"),
        ("", "in the box and in the player, or set the box to 50 Hz.")],
    "fault-3": [
        ("SEE", "Invented pictures between the real ones: smooth as live TV."),
        ("SAME?", SAME + "Turn off motion smoothing:"),
        ("", "TruMotion, Picture Clarity, Motionflow, Motion Clarity.")],
    "fault-4": [
        ("SEE", "Two pictures mixed into one: upright edges look double."),
        ("SAME?", SAME + "Turn on the frame rate match,"),
        ("", "in the box and in the player, or try another player.")],
    "fault-5": [
        ("SEE", "Pictures get lost on the way: a jump once a second."),
        ("SAME?", SAME + "Copy the file into the box,"),
        ("", "close the other apps and restart.")],
    "sharp-motion-60": [
        ("LOOK", "Follow the moving words with your eyes, and read them."),
        ("TRY", "LED Motion Clear or black frame insertion, off and then on."),
        ("GOOD", "With it on, the words are sharper. The picture gets darker."),
        ("NORMAL", "For films keep it off: at 24 the edges become double.")],

    # 5-processing
    "detail": [
        ("TRY", "Super Resolution or AI upscaling, off and then on."),
        ("GOOD", "The small letters get sharper, and nothing else changes."),
        ("IF NOT", "Outlines, or lines that are not in 5.4: they are invented."),
        ("", "Lower that setting, or turn it off.")],
    "detail-2160p": [
        ("LOOK", "This is the original. Compare 5.1, 5.2 and 5.3 with it."),
        ("GOOD", "No outlines around letters and lines."),
        ("IF NOT", "Lower Sharpness first, then play the other three.")],

    # 6-sound. {0}: what the display of a soundbar or receiver shows
    "pcm-stereo": [
        ("LISTEN", "Left and right play in turn: the yellow one."),
        ("GOOD", "Each sound comes from its own side. The display shows PCM."),
        ("IF NOT", "Swapped sides: swap the two speaker cables."),
        ("", "No sound: check the sound output of the TV.")],
    "pcm": [
        ("LISTEN", "One speaker at a time plays: the yellow one."),
        ("GOOD", "You hear every speaker. The display shows PCM or Multi."),
        ("NORMAL", "Only left and right play through ARC: this takes eARC."),
        ("IF NOT", "With eARC too: in the box, set surround sound to Automatic.")],
    "always-pcm": [
        ("LISTEN", "One speaker at a time plays: the yellow one."),
        ("GOOD", "You hear every speaker. The display shows PCM:"),
        ("", "the player always decodes this format."),
        ("IF NOT", "No sound: this format does not work here.")],
    "often-pcm": [
        ("LISTEN", "One speaker at a time plays: the yellow one."),
        ("GOOD", "You hear every speaker. The display shows {0}."),
        ("NORMAL", "The display shows PCM: many boxes decode this format."),
        ("IF NOT", "No sound: this format does not work here.")],
    "passed-on": [
        ("LISTEN", "One speaker at a time plays: the yellow one."),
        ("GOOD", "The display of the soundbar shows {0}."),
        ("IF NOT", "PCM: set the sound output to Pass through or Auto."),
        ("", "No sound: this format does not work here.")],
    "bass-steps": [
        ("LISTEN", "Ten steps, deeper and deeper, all equally strong in the file."),
        ("GOOD", "They fade only at the end: small speakers stop there."),
        ("IF NOT", "One in the middle is missing: move the subwoofer."),
        ("", "One booms: take the subwoofer out of the corner.")],
    "lip-sync": [
        ("LISTEN", "Where is the moving line when you hear the click?"),
        ("GOOD", "At 0, together with the flash."),
        ("IF NOT", "Right of 0: the sound is late. Lower the audio delay."),
        ("", "Left of 0: the sound is early. Raise the audio delay.")],
}
FAULTS = ("uneven steps", "25 pictures in 60 Hz", "smoothed", "two pictures in one", "lost pictures")

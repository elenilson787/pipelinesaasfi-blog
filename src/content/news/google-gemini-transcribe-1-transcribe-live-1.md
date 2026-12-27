---
title: "Google Launches Gemini Transcribe 1 and Transcribe Live 1 for Real-Time and Long-Form Audio"
description: "Google DeepMind's two new speech-to-text models cut streaming errors, handle recordings up to eight hours long in 93 languages, and power better automatic captions across YouTube and the Gemini app."
date: "December 11, 2026"
category: "ai"
image: "/images/news/google-gemini-transcribe-1-transcribe-live-1.webp"
imageAlt: "A recording studio with a professional microphone in the foreground and a mixing console in the background"
sourceName: "Dataconomy"
sourceUrl: "https://dataconomy.com/2026/12/11/google-launches-gemini-transcription-models-for-live-and/"
noindex: true
---

Google DeepMind has released two new speech-to-text models, Gemini Transcribe 1 and Gemini Transcribe Live 1, splitting transcription into two jobs: one for live conversations, the other for long recordings. Announced on December 10, the pair are the first Gemini Audio models under Google's new naming system, and both are adapted from Gemini 3 Pro.

Transcribe Live 1 is built for the moment speech happens. It targets real-time voice agents and phone calls, including compressed 8kHz telephony audio, and is designed to keep up with quick replies, background chatter and spoken alphanumeric codes such as booking references. It supports 88 languages and detects the spoken language automatically. Google says it cuts streaming errors by 36% compared with the previous 3.5 Transcribe Live model. On independent benchmarks, Artificial Analysis measured a 2.6% streaming word error rate, placing it third overall, while Google reports it ranked first for streaming word error rate and entity accuracy on Voice Arena.

Transcribe 1 handles the other side of the job: audio that already exists. It can process a single recording of up to eight hours without splitting the file, and Google says it runs about 30% faster than its predecessor, with its word error rate falling to 2.2% from 2.6%. It supports 93 languages and returns word-level timestamps, which makes it useful for synchronized captions and for searching inside long meetings, podcasts and compliance archives. On recordings shorter than 15 minutes it can also tell up to eight speakers apart.

## One vocabulary trick, shared by both

Both models let developers add up to 1,000 custom terms in a single request, so drug names, stock tickers, legal citations and company jargon come out spelled correctly instead of being guessed. That is a small feature with outsized value: in medical, legal and financial transcription, a single misheard term can change the meaning of a record.

The launch is aimed squarely at developers building voice products. Real-time voice platforms Pipecat, Agora, LiveKit and Stream are already integrating Transcribe Live 1, and both models are available now through the Gemini API and Google AI Studio, as well as to enterprises through Gemini for business.

## Where everyday users will meet them

The models are also rolling out to consumers. Google says the new transcription powers automatic captions in the Gemini app and on YouTube, covering standard videos and Shorts, with Chrome and Google Antigravity to follow. For YouTube creators and viewers, that should mean fewer garbled captions, especially on long videos and noisy recordings.

Google's own model card adds a note of caution: like other speech models, the pair can still produce inaccuracies or hallucinations, and may occasionally hit latency or timeouts. The improvement is real, but transcription is not yet a solved problem — and for anything where the exact wording matters, a human check still earns its place.

## Where the split helps

Splitting transcription into a live model and a long-form model matches how the work actually arrives: phone calls and voice agents need low-latency streaming, while eight-hour recordings need timestamps, speaker separation and searchability. The shared custom-vocabulary feature — up to 1,000 terms per request — is the detail professional users will feel most, since names and jargon are where transcripts usually fail. Google's own caution stands, though: inaccuracies and hallucinations remain possible, so exact-wording use cases still need a human check.

## Sources

- Dataconomy, "Google Launches Gemini Transcription Models For Live And Long Audio," December 11, 2026
- Google DeepMind, "Accurate, robust transcription for real-world audio," December 10, 2026
- Gadgets360, "Google Launches Gemini Transcribe Live 1, Transcribe 1 Audio Models With Support for 93 Languages," December 11, 2026
- Cover photo: Dejan Krsmanovic, CC BY 2.0, via Wikimedia Commons

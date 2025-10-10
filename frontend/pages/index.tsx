/**
 * Main application page for F5-TTS Portuguese
 */

import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import { useForm } from 'react-hook-form';
import { motion } from 'framer-motion';
import toast, { Toaster } from 'react-hot-toast';
import {
  FiMic,
  FiDownload,
  FiPlay,
  FiPause,
  FiSettings,
  FiVolume2,
} from 'react-icons/fi';

import { ttsApi, TTSRequest, VoiceInfo } from '@/services/api';

export default function Home() {
  const [voices, setVoices] = useState<VoiceInfo[]>([]);
  const [isGenerating, setIsGenerating] = useState(false);
  const [progress, setProgress] = useState(0);
  const [audioUrl, setAudioUrl] = useState<string | null>(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const audioRef = React.useRef<HTMLAudioElement>(null);

  const {
    register,
    handleSubmit,
    watch,
    formState: { errors },
  } = useForm<TTSRequest>({
    defaultValues: {
      text: '',
      voice_id: 'default',
      emotion: 'neutral',
      format: 'mp3',
      speed: 1.0,
    },
  });

  const textLength = watch('text')?.length || 0;

  useEffect(() => {
    // Load available voices
    loadVoices();
  }, []);

  const loadVoices = async () => {
    try {
      const voiceList = await ttsApi.getVoices();
      setVoices(voiceList);
    } catch (error) {
      console.error('Failed to load voices:', error);
      toast.error('Failed to load voices');
    }
  };

  const onSubmit = async (data: TTSRequest) => {
    setIsGenerating(true);
    setProgress(0);
    setAudioUrl(null);

    try {
      // Start generation
      const job = await ttsApi.generateSpeech(data);
      toast.success('Generation started!');

      // Wait for completion with progress updates
      const result = await ttsApi.waitForCompletion(job.job_id, (prog) => {
        setProgress(prog);
      });

      if (result.audio_url) {
        const url = ttsApi.getAudioUrl(result.audio_url.split('/').pop()!);
        setAudioUrl(url);
        toast.success('Audio generated successfully!');
      }
    } catch (error) {
      console.error('Generation failed:', error);
      toast.error('Failed to generate audio');
    } finally {
      setIsGenerating(false);
      setProgress(0);
    }
  };

  const handlePlayPause = () => {
    if (!audioRef.current) return;

    if (isPlaying) {
      audioRef.current.pause();
    } else {
      audioRef.current.play();
    }
    setIsPlaying(!isPlaying);
  };

  const handleDownload = async () => {
    if (!audioUrl) return;

    const fileId = audioUrl.split('/').pop();
    if (fileId) {
      await ttsApi.downloadAudio(fileId, `tts_audio_${Date.now()}.mp3`);
      toast.success('Audio downloaded!');
    }
  };

  return (
    <>
      <Head>
        <title>F5-TTS Portuguese - Text to Speech</title>
        <meta
          name="description"
          content="Convert Brazilian Portuguese text to natural speech using F5-TTS"
        />
        <link rel="icon" href="/favicon.ico" />
      </Head>

      <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
        <Toaster position="top-right" />

        {/* Header */}
        <header className="bg-white shadow-sm border-b border-gray-200">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-3">
                <FiMic className="text-primary-600 w-8 h-8" />
                <h1 className="text-2xl font-bold text-gray-900">
                  F5-TTS Portuguese
                </h1>
              </div>
              <button className="p-2 hover:bg-gray-100 rounded-lg transition-colors">
                <FiSettings className="w-5 h-5 text-gray-600" />
              </button>
            </div>
          </div>
        </header>

        {/* Main Content */}
        <main className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
              {/* Text Input Card */}
              <div className="bg-white rounded-xl shadow-md p-6">
                <div className="mb-4">
                  <label
                    htmlFor="text"
                    className="block text-sm font-medium text-gray-700 mb-2"
                  >
                    Text to Convert
                  </label>
                  <textarea
                    {...register('text', {
                      required: 'Text is required',
                      maxLength: {
                        value: 5000,
                        message: 'Text must be less than 5000 characters',
                      },
                    })}
                    rows={6}
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent resize-none"
                    placeholder="Enter your Portuguese text here..."
                  />
                  <div className="mt-2 flex justify-between items-center">
                    <span className="text-sm text-gray-500">
                      {textLength} / 5000 characters
                    </span>
                    {errors.text && (
                      <span className="text-sm text-red-500">
                        {errors.text.message}
                      </span>
                    )}
                  </div>
                </div>

                {/* Voice Settings */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Voice
                    </label>
                    <select
                      {...register('voice_id')}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                    >
                      {voices.map((voice) => (
                        <option key={voice.voice_id} value={voice.voice_id}>
                          {voice.name}
                        </option>
                      ))}
                    </select>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Emotion
                    </label>
                    <select
                      {...register('emotion')}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                    >
                      <option value="neutral">Neutral</option>
                      <option value="happy">Happy</option>
                      <option value="sad">Sad</option>
                      <option value="angry">Angry</option>
                      <option value="surprised">Surprised</option>
                      <option value="fearful">Fearful</option>
                    </select>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Speed
                    </label>
                    <input
                      {...register('speed', { min: 0.5, max: 2.0 })}
                      type="number"
                      step="0.1"
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                    />
                  </div>
                </div>

                {/* Generate Button */}
                <div className="mt-6">
                  <button
                    type="submit"
                    disabled={isGenerating || textLength === 0}
                    className="w-full bg-primary-600 text-white py-3 px-6 rounded-lg font-medium hover:bg-primary-700 transition-colors disabled:bg-gray-400 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
                  >
                    {isGenerating ? (
                      <>
                        <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white" />
                        <span>Generating...</span>
                      </>
                    ) : (
                      <>
                        <FiVolume2 className="w-5 h-5" />
                        <span>Generate Speech</span>
                      </>
                    )}
                  </button>
                </div>

                {/* Progress Bar */}
                {isGenerating && progress > 0 && (
                  <div className="mt-4">
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div
                        className="bg-primary-600 h-2 rounded-full transition-all duration-300"
                        style={{ width: `${progress}%` }}
                      />
                    </div>
                    <p className="text-sm text-gray-600 mt-2 text-center">
                      Processing: {progress}%
                    </p>
                  </div>
                )}
              </div>

              {/* Audio Player Card */}
              {audioUrl && (
                <motion.div
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  className="bg-white rounded-xl shadow-md p-6"
                >
                  <h3 className="text-lg font-semibold mb-4">Generated Audio</h3>

                  <audio
                    ref={audioRef}
                    src={audioUrl}
                    onEnded={() => setIsPlaying(false)}
                    className="hidden"
                  />

                  <div className="flex items-center space-x-4">
                    <button
                      type="button"
                      onClick={handlePlayPause}
                      className="p-3 bg-primary-100 text-primary-600 rounded-full hover:bg-primary-200 transition-colors"
                    >
                      {isPlaying ? (
                        <FiPause className="w-6 h-6" />
                      ) : (
                        <FiPlay className="w-6 h-6" />
                      )}
                    </button>

                    <div className="flex-1 bg-gray-200 rounded-full h-2">
                      <div className="bg-primary-600 h-2 rounded-full w-0" />
                    </div>

                    <button
                      type="button"
                      onClick={handleDownload}
                      className="p-3 bg-gray-100 text-gray-600 rounded-full hover:bg-gray-200 transition-colors"
                    >
                      <FiDownload className="w-5 h-5" />
                    </button>
                  </div>
                </motion.div>
              )}
            </form>
          </motion.div>
        </main>

        {/* Footer */}
        <footer className="mt-auto py-6 text-center text-gray-600">
          <p className="text-sm">
            Powered by F5-TTS Portuguese Model | Licensed under CC-BY-NC-4.0
          </p>
        </footer>
      </div>
    </>
  );
}
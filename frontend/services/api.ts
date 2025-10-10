/**
 * API service for TTS application
 */

import axios, { AxiosInstance, AxiosError } from 'axios';
import { saveAs } from 'file-saver';

// Types
export interface TTSRequest {
  text: string;
  voice_id?: string;
  emotion?: 'neutral' | 'happy' | 'sad' | 'angry' | 'surprised' | 'fearful';
  format?: 'mp3' | 'wav' | 'ogg';
  speed?: number;
}

export interface TTSResponse {
  job_id: string;
  status: 'pending' | 'processing' | 'completed' | 'failed';
  audio_url?: string;
  duration_seconds?: number;
  message?: string;
  created_at: string;
}

export interface VoiceInfo {
  voice_id: string;
  name: string;
  language: string;
  gender?: string;
  emotions: string[];
  sample_url?: string;
}

export interface JobStatusResponse {
  job_id: string;
  status: 'pending' | 'processing' | 'completed' | 'failed';
  progress?: number;
  estimated_time_remaining?: number;
  result?: TTSResponse;
}

// API client setup
class TTSApiClient {
  private api: AxiosInstance;
  private baseURL: string;

  constructor() {
    this.baseURL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

    this.api = axios.create({
      baseURL: this.baseURL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor
    this.api.interceptors.request.use(
      (config) => {
        // Add auth token if available
        const token = localStorage.getItem('auth_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor
    this.api.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        if (error.response?.status === 401) {
          // Handle unauthorized
          localStorage.removeItem('auth_token');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  /**
   * Generate speech from text
   */
  async generateSpeech(request: TTSRequest): Promise<TTSResponse> {
    try {
      const response = await this.api.post<TTSResponse>('/api/tts/generate', request);
      return response.data;
    } catch (error) {
      console.error('Error generating speech:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Check job status
   */
  async getJobStatus(jobId: string): Promise<JobStatusResponse> {
    try {
      const response = await this.api.get<JobStatusResponse>(`/api/tts/status/${jobId}`);
      return response.data;
    } catch (error) {
      console.error('Error getting job status:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Poll job status until completion
   */
  async waitForCompletion(
    jobId: string,
    onProgress?: (progress: number) => void,
    maxAttempts: number = 60,
    interval: number = 1000
  ): Promise<TTSResponse> {
    let attempts = 0;

    while (attempts < maxAttempts) {
      const status = await this.getJobStatus(jobId);

      if (status.progress && onProgress) {
        onProgress(status.progress);
      }

      if (status.status === 'completed' && status.result) {
        return status.result;
      }

      if (status.status === 'failed') {
        throw new Error(status.result?.message || 'Job failed');
      }

      await new Promise((resolve) => setTimeout(resolve, interval));
      attempts++;
    }

    throw new Error('Job timeout - exceeded maximum attempts');
  }

  /**
   * Download audio file
   */
  async downloadAudio(fileId: string, filename?: string): Promise<void> {
    try {
      const response = await this.api.get(`/api/tts/download/${fileId}`, {
        responseType: 'blob',
      });

      const defaultFilename = filename || `audio_${Date.now()}.mp3`;
      saveAs(response.data, defaultFilename);
    } catch (error) {
      console.error('Error downloading audio:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Get audio URL for streaming
   */
  getAudioUrl(fileId: string): string {
    return `${this.baseURL}/audio/${fileId}`;
  }

  /**
   * Get list of available voices
   */
  async getVoices(): Promise<VoiceInfo[]> {
    try {
      const response = await this.api.get<VoiceInfo[]>('/api/tts/voices');
      return response.data;
    } catch (error) {
      console.error('Error getting voices:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Cancel a job
   */
  async cancelJob(jobId: string): Promise<void> {
    try {
      await this.api.delete(`/api/tts/job/${jobId}`);
    } catch (error) {
      console.error('Error cancelling job:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Generate and download speech (convenience method)
   */
  async generateAndDownload(
    request: TTSRequest,
    onProgress?: (progress: number) => void
  ): Promise<string> {
    // Start generation
    const job = await this.generateSpeech(request);

    // Wait for completion
    const result = await this.waitForCompletion(job.job_id, onProgress);

    if (!result.audio_url) {
      throw new Error('No audio URL in response');
    }

    // Extract file ID from URL
    const fileId = result.audio_url.split('/').pop();
    if (!fileId) {
      throw new Error('Invalid audio URL');
    }

    // Download the file
    const filename = `tts_${request.emotion || 'neutral'}_${Date.now()}.${request.format || 'mp3'}`;
    await this.downloadAudio(fileId, filename);

    return this.getAudioUrl(fileId);
  }

  /**
   * Handle API errors
   */
  private handleError(error: any): Error {
    if (axios.isAxiosError(error)) {
      const axiosError = error as AxiosError<{ message?: string; detail?: string }>;

      if (axiosError.response) {
        const message =
          axiosError.response.data?.message ||
          axiosError.response.data?.detail ||
          `API Error: ${axiosError.response.status}`;
        return new Error(message);
      } else if (axiosError.request) {
        return new Error('Network error - unable to reach server');
      }
    }

    return error instanceof Error ? error : new Error('Unknown error occurred');
  }
}

// Export singleton instance
export const ttsApi = new TTSApiClient();

// Export convenience functions
export const generateSpeech = ttsApi.generateSpeech.bind(ttsApi);
export const getJobStatus = ttsApi.getJobStatus.bind(ttsApi);
export const waitForCompletion = ttsApi.waitForCompletion.bind(ttsApi);
export const downloadAudio = ttsApi.downloadAudio.bind(ttsApi);
export const getVoices = ttsApi.getVoices.bind(ttsApi);
export const cancelJob = ttsApi.cancelJob.bind(ttsApi);
export const generateAndDownload = ttsApi.generateAndDownload.bind(ttsApi);
export const getAudioUrl = ttsApi.getAudioUrl.bind(ttsApi);
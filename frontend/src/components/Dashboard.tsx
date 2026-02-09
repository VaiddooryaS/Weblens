import React, { useState } from 'react';
import {
  BarChart,
  Bar,
  RadarChart,
  Radar,
  LineChart,
  Line,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  ScatterChart,
  Scatter,
  PolarAngleAxis,
} from 'recharts';
import { AnalysisResponse } from '../types/analytics';
import HelpIcon from './HelpIcon';
import SectionHeader from './SectionHeader';
import CustomChartTooltip from './CustomChartTooltip';
import { getMetricHelp, getSectionHelp } from '../data/MetricDefinitions';

interface DashboardProps {
  data: AnalysisResponse;
}

const COLORS = [
  '#3B82F6',
  '#8B5CF6',
  '#EC4899',
  '#F59E0B',
  '#10B981',
  '#06B6D4',
  '#6366F1',
  '#F43F5E',
];

export default function Dashboard({ data }: DashboardProps) {
  const [activeTab, setActiveTab] = useState<
    'overview' | 'content' | 'seo' | 'tech' | 'security' | 'exposure' | 'engagement'
  >('overview');

  // Score Visualizations
  const scoreData = [
    {
      category: 'Content',
      value: Math.round(data.content_intelligence.content_quality_score),
      fullMark: 100,
    },
    {
      category: 'SEO',
      value: Math.round(data.seo_analysis.overall_seo_score),
      fullMark: 100,
    },
    {
      category: 'Performance',
      value: Math.round(data.performance_metrics.optimization_score),
      fullMark: 100,
    },
    {
      category: 'Security',
      value: Math.round(data.security_analysis.security_score),
      fullMark: 100,
    },
    {
      category: 'Accessibility',
      value: Math.round(data.accessibility_hints.accessibility_score),
      fullMark: 100,
    },
  ];

  const sentimentData = [
    {
      name: 'Positive',
      value: Math.round((data.sentiment_analysis.polarity + 1) * 50),
      fill: '#10B981',
    },
    {
      name: 'Neutral',
      value: Math.round(50 - Math.abs(data.sentiment_analysis.polarity * 50)),
      fill: '#6B7280',
    },
    {
      name: 'Negative',
      value: Math.round(Math.max(0, (1 - data.sentiment_analysis.polarity) * 50 - 50)),
      fill: '#EF4444',
    },
  ].filter((d) => d.value > 0);

  const engagementData = [
    { name: 'Internal Links', value: data.engagement_proxies.internal_links },
    { name: 'External Links', value: data.engagement_proxies.external_links },
    { name: 'Images', value: data.engagement_proxies.image_count },
    { name: 'Videos', value: data.engagement_proxies.video_count },
    { name: 'Forms', value: data.structural_quality.form_count },
  ];

  const readabilityData = [
    { metric: 'Flesch Reading', value: data.content_intelligence.flesch_reading_ease },
    { metric: 'Kincaid Grade', value: data.content_intelligence.flesch_kincaid_grade * 10 },
    { metric: 'Gunning Fog', value: data.content_intelligence.gunning_fog_index * 10 },
    { metric: 'Avg Word Len', value: data.content_intelligence.avg_word_length * 10 },
  ];

  const technologyData = [
    { name: 'Frontend', value: data.technology_stack.frameworks.length },
    { name: 'Libraries', value: data.technology_stack.javascript_libraries.length },
    { name: 'Analytics', value: data.technology_stack.analytics_tools.length },
    { name: 'Extensions', value: data.technology_stack.detected_technologies.length },
  ];

  const securityHeadersData = Object.entries(data.backend_exposure.security_headers || {})
    .slice(0, 8)
    .map(([name, present]) => ({
      header: name.replace(/_/g, ' ').toUpperCase(),
      status: present ? 1 : 0,
    }));

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="glass-card p-6 border-l-4 border-brand-500">
        <div className="flex items-start justify-between mb-4">
          <div>
            <h1 className="text-4xl font-black text-gray-900 dark:text-white mb-2">
              {data.page_title || data.domain}
            </h1>
            <p className="text-gray-600 dark:text-gray-400 space-x-4">
              <span>🌍 {data.domain}</span>
              <span>📊 Score: {data.overall_score?.toFixed(1) || 'N/A'}/100</span>
              <span>⭐ Grade: {data.grade}</span>
            </p>
          </div>
          <div className="text-right">
            {data.favicon_url && (
              <img
                src={data.favicon_url}
                alt="Favicon"
                className="w-16 h-16 rounded-lg shadow-lg"
              />
            )}
          </div>
        </div>

        {data.meta_description && (
          <p className="text-gray-700 dark:text-gray-300 italic mb-4 text-sm">
            "{data.meta_description}"
          </p>
        )}

        <p className="text-gray-600 dark:text-gray-400 text-sm">
          📌 {data.executive_summary}
        </p>
      </div>

      {/* KPI Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
        <KPICard
          label="Content Depth"
          value={Math.round(data.content_intelligence.content_quality_score)}
          icon="📝"
          insight={data.content_intelligence.insight}
          metricKey="content_quality_score"
        />
        <KPICard
          label="Readability"
          value={Math.round(data.content_intelligence.flesch_reading_ease)}
          icon="📖"
          insight={`Flesch Reading Ease: ${data.content_intelligence.reading_difficulty}`}
          metricKey="flesch_reading_ease"
        />
        <KPICard
          label="SEO Score"
          value={Math.round(data.seo_analysis.overall_seo_score)}
          icon="🔍"
          insight={data.seo_analysis.insight}
          metricKey="overall_seo_score"
        />
        <KPICard
          label="Sentiment"
          value={Math.round((data.sentiment_analysis.polarity + 1) * 50)}
          icon="😊"
          insight={data.sentiment_analysis.sentiment_label}
          metricKey="sentiment_polarity"
        />
        <KPICard
          label="Performance"
          value={Math.round(data.performance_metrics.optimization_score)}
          icon="⚡"
          insight={`${data.performance_metrics.response_time_ms}ms response time`}
          metricKey="optimization_score"
        />
      </div>

      {/* Tabs */}
      <div className="glass-card">
        <div className="flex overflow-x-auto border-b border-gray-200 dark:border-gray-700">
          {[
            { id: 'overview' as const, label: '📊 Overview', icon: '📊' },
            { id: 'content' as const, label: '📝 Content', icon: '📝' },
            { id: 'seo' as const, label: '🔍 SEO', icon: '🔍' },
            { id: 'tech' as const, label: '⚙️ Tech Stack', icon: '⚙️' },
            { id: 'security' as const, label: '🔒 Security', icon: '🔒' },
            { id: 'exposure' as const, label: '🔓 Backend', icon: '🔓' },
            { id: 'engagement' as const, label: '💬 Engagement', icon: '💬' },
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`flex-shrink-0 px-6 py-4 font-medium text-sm whitespace-nowrap transition-all ${
                activeTab === tab.id
                  ? 'border-b-2 border-brand-500 text-brand-600 dark:text-brand-400'
                  : 'text-gray-600 dark:text-gray-400 hover:text-gray-900 dark:hover:text-gray-300'
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>

        <div className="p-6">
          {activeTab === 'overview' && <OverviewTab data={data} scoreData={scoreData} />}
          {activeTab === 'content' && <ContentTab data={data} readabilityData={readabilityData} />}
          {activeTab === 'seo' && <SEOTab data={data} />}
          {activeTab === 'tech' && <TechTab data={data} technologyData={technologyData} />}
          {activeTab === 'security' && <SecurityTab data={data} securityHeadersData={securityHeadersData} />}
          {activeTab === 'exposure' && <ExposureTab data={data} />}
          {activeTab === 'engagement' && <EngagementTab data={data} engagementData={engagementData} />}
        </div>
      </div>
    </div>
  );
}

function KPICard({
  label,
  value,
  icon,
  insight,
  metricKey,
}: {
  label: string;
  value: number;
  icon: string;
  insight: string;
  metricKey?: string;
}) {
  const getColor = (val: number) => {
    if (val >= 80) return 'text-green-500';
    if (val >= 60) return 'text-yellow-500';
    if (val >= 40) return 'text-orange-500';
    return 'text-red-500';
  };

  const metricHelp = metricKey ? getMetricHelp(metricKey) : null;

  return (
    <div className="glass-card p-4 hover:shadow-lg transition-all border border-gray-200/50 dark:border-gray-700/50">
      <div className="flex items-center justify-between mb-2">
        <div className="flex items-center gap-1">
          <span className="text-2xl">{icon}</span>
          {metricHelp && (
            <HelpIcon
              title={metricHelp.name}
              description={metricHelp.description}
              ranges={metricHelp.interpretation.ranges}
              lowMeans={metricHelp.interpretation.low_means}
              highMeans={metricHelp.interpretation.high_means}
              actionable={metricHelp.actionable}
              size="sm"
              position="bottom"
            />
          )}
        </div>
        <span className={`text-3xl font-black ${getColor(value)}`}>{value}</span>
      </div>
      <p className="text-sm text-gray-600 dark:text-gray-400 font-medium">{label}</p>
      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2 mt-2">
        <div
          className={`h-2 rounded-full transition-all ${getColor(value).replace('text-', 'bg-')}`}
          style={{ width: `${Math.min(value, 100)}%` }}
        />
      </div>
    </div>
  );
}

function OverviewTab({
  data,
  scoreData,
}: {
  data: AnalysisResponse;
  scoreData: Array<{ category: string; value: number; fullMark: number }>;
}) {
  return (
    <div className="space-y-6">
      <SectionHeader title="Overview Analytics" icon="📊" sectionKey="overview" />
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Radar Chart */}
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            📊 Overall Metrics
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <RadarChart data={scoreData}>
              <CartesianGrid strokeDasharray="3 3" />
              <PolarAngleAxis dataKey="category" />
              <Radar
                name="Score"
                dataKey="value"
                stroke="#3B82F6"
                fill="#3B82F6"
                fillOpacity={0.6}
              />
              <Tooltip content={<CustomChartTooltip />} />
            </RadarChart>
          </ResponsiveContainer>
        </div>

        {/* Sentiment Distribution */}
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            💭 Sentiment Analysis
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={[
                  {
                    name: 'Positive',
                    value: Math.round((data.sentiment_analysis.polarity + 1) * 50),
                  },
                  {
                    name: 'Neutral',
                    value: 50 - Math.abs(data.sentiment_analysis.polarity * 50),
                  },
                  {
                    name: 'Negative',
                    value: Math.max(0, (1 - data.sentiment_analysis.polarity) * 50 - 50),
                  },
                ].filter((d) => d.value > 0)}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}%`}
                outerRadius={100}
                fill="#8884d8"
                dataKey="value"
              >
                {COLORS.map((color, index) => (
                  <Cell key={`cell-${index}`} fill={color} />
                ))}
              </Pie>
              <Tooltip content={<CustomChartTooltip />} />
            </PieChart>
          </ResponsiveContainer>
          <div className="mt-4 space-y-2 text-sm">
            <p>
              <span className="font-semibold">Polarity:</span> {data.sentiment_analysis.polarity.toFixed(2)}
            </p>
            <p>
              <span className="font-semibold">Tone:</span> {data.sentiment_analysis.emotional_tone}
            </p>
            <p>
              <span className="font-semibold">Trust Signal:</span> {data.sentiment_analysis.trust_signal}
            </p>
          </div>
        </div>
      </div>

      {/* Domain & Classification */}
      <div className="glass-card p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
          🏷️ Domain Classification
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <p className="text-sm text-gray-600 dark:text-gray-400 mb-1">Primary Type</p>
            <p className="text-2xl font-black text-brand-500">
              {data.domain_classification.primary_type}
            </p>
            <p className="text-xs text-gray-500 mt-1">
              Confidence: {(data.domain_classification.confidence * 100).toFixed(0)}%
            </p>
          </div>
          <div>
            <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">Secondary Types</p>
            <div className="flex flex-wrap gap-2">
              {data.domain_classification.secondary_types.slice(0, 3).map((type, i) => (
                <span
                  key={i}
                  className="px-3 py-1 rounded-full bg-brand-500/10 text-brand-600 dark:text-brand-400 text-xs font-medium"
                >
                  {type}
                </span>
              ))}
            </div>
          </div>
          <div className="md:col-span-2">
            <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">Industry Hints</p>
            <div className="flex flex-wrap gap-2">
              {data.domain_classification.industry_hints.slice(0, 5).map((hint, i) => (
                <span
                  key={i}
                  className="px-3 py-1 rounded-full bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300 text-xs"
                >
                  {hint}
                </span>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function ContentTab({
  data,
  readabilityData,
}: {
  data: AnalysisResponse;
  readabilityData: Array<{ metric: string; value: number }>;
}) {
  const contentTypeData = [
    { type: 'Words', count: data.content_intelligence.word_count },
    { type: 'Sentences', count: data.content_intelligence.sentence_count },
    { type: 'Paragraphs', count: data.content_intelligence.paragraph_count },
  ];

  return (
    <div className="space-y-6">
      <SectionHeader title="Content Intelligence" icon="📝" sectionKey="content" />
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="glass-card p-4">
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">📚 Word Count</p>
          <p className="text-4xl font-black text-brand-500">
            {data.content_intelligence.word_count.toLocaleString()}
          </p>
          <p className="text-xs text-gray-500 mt-2">
            Avg. {data.content_intelligence.avg_word_length.toFixed(1)} chars/word
          </p>
        </div>
        <div className="glass-card p-4">
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">⏱️ Reading Time</p>
          <p className="text-4xl font-black text-brand-500">
            {data.content_intelligence.estimated_reading_time_min}
          </p>
          <p className="text-xs text-gray-500 mt-2">minutes</p>
        </div>
        <div className="glass-card p-4">
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">📖 Readability</p>
          <p className="text-4xl font-black text-brand-500">
            {data.content_intelligence.reading_difficulty}
          </p>
          <p className="text-xs text-gray-500 mt-2">
            Grade: {data.content_intelligence.flesch_kincaid_grade.toFixed(1)}
          </p>
        </div>
      </div>

      {/* Readability Metrics */}
      <div className="glass-card p-4">
        <div className="flex items-center gap-2 mb-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white">
            📊 Readability Metrics
          </h3>
          <HelpIcon
            title="Readability Metrics"
            description="These metrics analyze how easy your content is to read and understand. Lower reading difficulty scores mean content is easier to understand for a wider audience."
            ranges={{
              "Flesch Reading": "0-100 scale (higher = easier)",
              "Kincaid Grade": "US grade level needed (lower = easier)",
              "Gunning Fog": "Years of education needed (lower = easier)",
              "Avg Word Len": "Characters per word (lower = simpler)"
            }}
            lowMeans="Low Flesch scores or high grade levels mean content is complex and may be difficult for general audiences to understand."
            highMeans="High Flesch scores (70-100) mean content is accessible to most readers. Aim for 60-70 for general audiences."
            actionable="Simplify complex sentences, use shorter words, break long paragraphs, and aim for Flesch score of 60+ for general audiences."
            size="sm"
          />
        </div>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={readabilityData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="metric" />
            <YAxis />
            <Tooltip content={<CustomChartTooltip />} />
            <Bar dataKey="value" fill="#8B5CF6" radius={[8, 8, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Top Words */}
      <div className="glass-card p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
          🔤 Top Keywords
        </h3>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-3">
          {data.content_intelligence.top_words.slice(0, 10).map((word, i) => (
            <div key={i} className="bg-gradient-to-br from-brand-500/10 to-brand-500/5 p-3 rounded-lg">
              <p className="font-semibold text-gray-900 dark:text-white text-sm truncate">
                {word.word}
              </p>
              <p className="text-xs text-gray-500">{word.count} occurrences</p>
            </div>
          ))}
        </div>
      </div>

      {/* Topics */}
      {data.topic_modeling.topics.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            🎯 Content Topics
          </h3>
          <div className="space-y-3">
            {data.topic_modeling.topics.slice(0, 5).map((topic, i) => (
              <div key={i} className="border border-gray-200 dark:border-gray-700 rounded-lg p-3">
                <div className="flex items-center justify-between mb-2">
                  <p className="font-semibold text-gray-900 dark:text-white">
                    Topic {topic.topic_id}: {topic.label}
                  </p>
                  <span className="text-xs font-bold text-brand-500">
                    {(topic.weight * 100).toFixed(0)}%
                  </span>
                </div>
                <div className="flex flex-wrap gap-2">
                  {topic.keywords.slice(0, 5).map((kw, j) => (
                    <span
                      key={j}
                      className="text-xs px-2 py-1 rounded-full bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300"
                    >
                      {kw}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function SEOTab({ data }: { data: AnalysisResponse }) {
  const seoMetrics = [
    { metric: 'Title Length', value: data.seo_analysis.title_length, optimal: '50-60' },
    { metric: 'Description Length', value: data.seo_analysis.meta_description_length, optimal: '150-160' },
    { metric: 'H1 Tags', value: data.seo_analysis.h1_tags.length, optimal: '1' },
    { metric: 'Image Alt Coverage', value: data.seo_analysis.img_alt_coverage, optimal: '90-100%' },
  ];

  return (
    <div className="space-y-6">
      <SectionHeader title="SEO Analysis" icon="🔍" sectionKey="seo" />
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div className="glass-card p-4">
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">📄 Page Title</p>
          <p className="text-sm font-semibold text-gray-900 dark:text-white mb-2">
            {data.seo_analysis.title_tag}
          </p>
          <p className="text-xs text-gray-500">
            Length: {data.seo_analysis.title_length} characters (optimal: 50-60)
          </p>
        </div>

        <div className="glass-card p-4">
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">🔎 Meta Description</p>
          <p className="text-sm font-semibold text-gray-900 dark:text-white mb-2 line-clamp-2">
            {data.seo_analysis.meta_description}
          </p>
          <p className="text-xs text-gray-500">
            Length: {data.seo_analysis.meta_description_length} characters (optimal: 150-160)
          </p>
        </div>
      </div>

      {/* Structured Data */}
      {data.seo_analysis.structured_data.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            🏷️ Structured Data
          </h3>
          <div className="space-y-3">
            {data.seo_analysis.structured_data.slice(0, 5).map((schema, i) => (
              <div key={i} className="border border-gray-200 dark:border-gray-700 rounded-lg p-3">
                <p className="font-semibold text-gray-900 dark:text-white text-sm">{schema.type}</p>
                <p className="text-xs text-gray-600 dark:text-gray-400 mt-1">{schema.name}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* OG Tags */}
      {Object.keys(data.seo_analysis.og_tags || {}).length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            🌐 Open Graph
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {Object.entries(data.seo_analysis.og_tags).slice(0, 6).map(([key, value]) => (
              <div key={key} className="border border-gray-200 dark:border-gray-700 rounded-lg p-3">
                <p className="text-xs font-mono text-gray-500 mb-1">{key}</p>
                <p className="text-sm font-semibold text-gray-900 dark:text-white truncate">
                  {typeof value === 'string' ? value : JSON.stringify(value)}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recommendations */}
      {data.seo_analysis.recommendations.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            💡 SEO Recommendations
          </h3>
          <ul className="space-y-2">
            {data.seo_analysis.recommendations.slice(0, 8).map((rec, i) => (
              <li key={i} className="flex items-start gap-2 text-sm text-gray-700 dark:text-gray-300">
                <span className="text-brand-500 font-bold mt-1">→</span>
                <span>{rec}</span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

function TechTab({
  data,
  technologyData,
}: {
  data: AnalysisResponse;
  technologyData: Array<{ name: string; value: number }>;
}) {
  return (
    <div className="space-y-6">
      <SectionHeader title="Technology Stack" icon="⚙️" sectionKey="tech" />
      <div className="glass-card p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
          📊 Technology Breakdown
        </h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={technologyData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis />
            <Tooltip content={<CustomChartTooltip />} />
            <Bar dataKey="value" fill="#EC4899" radius={[8, 8, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Frameworks */}
        {data.technology_stack.frameworks.length > 0 && (
          <div className="glass-card p-4">
            <h3 className="font-bold text-gray-900 dark:text-white mb-3">⚛️ Frameworks</h3>
            <div className="flex flex-wrap gap-2">
              {data.technology_stack.frameworks.map((fw, i) => (
                <span
                  key={i}
                  className="px-3 py-1 rounded-full bg-blue-500/10 text-blue-600 dark:text-blue-400 text-xs font-medium"
                >
                  {fw}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* JS Libraries */}
        {data.technology_stack.javascript_libraries.length > 0 && (
          <div className="glass-card p-4">
            <h3 className="font-bold text-gray-900 dark:text-white mb-3">📚 Libraries</h3>
            <div className="flex flex-wrap gap-2">
              {data.technology_stack.javascript_libraries.slice(0, 6).map((lib, i) => (
                <span
                  key={i}
                  className="px-3 py-1 rounded-full bg-yellow-500/10 text-yellow-600 dark:text-yellow-400 text-xs font-medium"
                >
                  {lib}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* Analytics Tools */}
        {data.technology_stack.analytics_tools.length > 0 && (
          <div className="glass-card p-4">
            <h3 className="font-bold text-gray-900 dark:text-white mb-3">📈 Analytics</h3>
            <div className="flex flex-wrap gap-2">
              {data.technology_stack.analytics_tools.map((tool, i) => (
                <span
                  key={i}
                  className="px-3 py-1 rounded-full bg-green-500/10 text-green-600 dark:text-green-400 text-xs font-medium"
                >
                  {tool}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* CDN & Hosting */}
        <div className="glass-card p-4">
          <h3 className="font-bold text-gray-900 dark:text-white mb-3">🌐 Infrastructure</h3>
          <div className="space-y-2 text-sm">
            {data.technology_stack.cdn && (
              <p>
                <span className="text-gray-600 dark:text-gray-400">CDN:</span>{' '}
                <span className="font-semibold">{data.technology_stack.cdn}</span>
              </p>
            )}
            {data.technology_stack.server_technology && (
              <p>
                <span className="text-gray-600 dark:text-gray-400">Server:</span>{' '}
                <span className="font-semibold">{data.technology_stack.server_technology}</span>
              </p>
            )}
            {data.backend_exposure.cdn_detected && (
              <p>
                <span className="text-gray-600 dark:text-gray-400">Detected CDN:</span>{' '}
                <span className="font-semibold">{data.backend_exposure.cdn_detected}</span>
              </p>
            )}
          </div>
        </div>
      </div>

      {/* Detected Technologies */}
      {data.technology_stack.detected_technologies.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            🔍 All Detected Technologies
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
            {data.technology_stack.detected_technologies.slice(0, 15).map((tech, i) => (
              <div key={i} className="border border-gray-200 dark:border-gray-700 rounded-lg p-3">
                <p className="font-semibold text-gray-900 dark:text-white text-sm">{tech.name}</p>
                <p className="text-xs text-gray-500 mt-1">{tech.category}</p>
                <p className="text-xs text-brand-500 font-mono mt-1">
                  {(tech.confidence * 100).toFixed(0)}%
                </p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function SecurityTab({
  data,
  securityHeadersData,
}: {
  data: AnalysisResponse;
  securityHeadersData: Array<{ header: string; status: number }>;
}) {
  return (
    <div className="space-y-6">
      <SectionHeader title="Security Analysis" icon="🔒" sectionKey="security" />
      <div className="glass-card p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
          🔒 Security Score: {data.security_analysis.security_score.toFixed(1)}/100
        </h3>
        <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-4">
          <div
            className="h-4 rounded-full bg-gradient-to-r from-green-500 to-blue-500"
            style={{ width: `${data.security_analysis.security_score}%` }}
          />
        </div>
      </div>

      {/* Security Headers */}
      <div className="glass-card p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
          🛡️ Security Headers
        </h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={securityHeadersData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="header" angle={-45} textAnchor="end" height={100} />
            <YAxis />
            <Tooltip content={<CustomChartTooltip />} />
            <Bar dataKey="status" fill="#10B981" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* SSL & HTTPS */}
      <div className="glass-card p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">🔐 HTTPS & SSL</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {/* SSL Certificate Validity: Not present in SecurityAnalysis type, so remove this block */}
          <div className="border border-gray-200 dark:border-gray-700 rounded-lg p-4">
            <p className="text-sm font-semibold text-gray-900 dark:text-white mb-2">
              Server Information
            </p>
            <p className="text-xs text-gray-600 dark:text-gray-400">
              {data.backend_exposure.server_info}
            </p>
          </div>
        </div>
      </div>

      {/* Vulnerabilities */}
      {data.security_analysis.vulnerabilities && data.security_analysis.vulnerabilities.length > 0 && (
        <div className="glass-card p-4 border-l-4 border-red-500">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            ⚠️ Known Vulnerabilities
          </h3>
          <ul className="space-y-2">
            {data.security_analysis.vulnerabilities.map((vuln: string, i: number) => (
              <li key={i} className="text-sm text-red-600 dark:text-red-400">
                • {vuln}
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Security Recommendations */}
      {data.security_analysis.recommendations && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            💡 Security Recommendations
          </h3>
          <ul className="space-y-2">
            {data.security_analysis.recommendations.slice(0, 6).map((rec, i) => (
              <li key={i} className="flex items-start gap-2 text-sm text-gray-700 dark:text-gray-300">
                <span className="text-brand-500 font-bold mt-1">→</span>
                <span>{rec}</span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

function ExposureTab({ data }: { data: AnalysisResponse }) {
  return (
    <div className="space-y-6">
      <SectionHeader title="Backend Exposure" icon="🔓" sectionKey="exposure" />
      {/* Embedded JSON */}
      {data.backend_exposure.embedded_json && data.backend_exposure.embedded_json.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            📊 Embedded JSON ({data.backend_exposure.embedded_json.length})
          </h3>
          <div className="space-y-3">
            {data.backend_exposure.embedded_json.slice(0, 8).map((json, i) => (
              <div key={i} className="border border-gray-200 dark:border-gray-700 rounded-lg p-3">
                <div className="flex items-center justify-between mb-2">
                  <p className="font-semibold text-gray-900 dark:text-white text-sm">
                    {json.type}
                  </p>
                  <span className="text-xs px-2 py-1 rounded-full bg-blue-500/10 text-blue-600 dark:text-blue-400">
                    {json.schema_type}
                  </span>
                </div>
                <p className="text-xs text-gray-600 dark:text-gray-400 mb-2 font-mono line-clamp-2">
                  {json.preview}
                </p>
                <p className="text-xs text-gray-500">
                  Significance: <span className="font-semibold">{json.significance}</span>
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* API References */}
      {data.backend_exposure.api_references && data.backend_exposure.api_references.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            🔌 API References ({data.backend_exposure.api_references.length})
          </h3>
          <div className="space-y-3">
            {data.backend_exposure.api_references.slice(0, 8).map((api, i) => (
              <div key={i} className="border border-gray-200 dark:border-gray-700 rounded-lg p-3">
                <div className="flex items-center justify-between mb-2">
                  <p className="font-semibold text-gray-900 dark:text-white text-sm font-mono">
                    {api.method}
                  </p>
                  <span className="text-xs px-2 py-1 rounded-full bg-purple-500/10 text-purple-600 dark:text-purple-400">
                    {api.type}
                  </span>
                </div>
                <p className="text-xs text-gray-600 dark:text-gray-400 mb-2 font-mono truncate">
                  {api.endpoint}
                </p>
                <p className="text-xs text-gray-500">
                  {api.significance}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Cookies */}
      {data.backend_exposure.cookies_analysis && data.backend_exposure.cookies_analysis.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            🍪 Cookies ({data.backend_exposure.cookies_analysis.length})
          </h3>
          <div className="space-y-2 text-sm">
            {data.backend_exposure.cookies_analysis.slice(0, 10).map((cookie, i) => (
              <div key={i} className="border border-gray-200 dark:border-gray-700 rounded-lg p-2 text-xs">
                <p className="font-semibold text-gray-900 dark:text-white">
                  {cookie.name}
                  <span className="ml-2 {cookie.secure ? 'text-green-600' : 'text-red-600'}">
                    {cookie.secure ? '🔒 Secure' : '⚠️ Not Secure'}
                  </span>
                </p>
                <p className="text-gray-500 mt-1">{cookie.purpose}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Infrastructure Signals */}
      {data.backend_exposure.infrastructure_signals && data.backend_exposure.infrastructure_signals.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            🏗️ Infrastructure Signals
          </h3>
          <div className="flex flex-wrap gap-2">
            {data.backend_exposure.infrastructure_signals.map((signal, i) => (
              <span
                key={i}
                className="px-3 py-1 rounded-full bg-gradient-to-r from-indigo-500/10 to-purple-500/10 text-indigo-600 dark:text-indigo-400 text-xs font-medium"
              >
                {signal}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Robots.txt & Sitemap */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div className="glass-card p-4">
          <h3 className="font-bold text-gray-900 dark:text-white mb-2">🤖 robots.txt</h3>
          <p className="text-sm text-gray-600 dark:text-gray-400">
            {data.backend_exposure.robots_txt ? (
              <span className="text-green-600 dark:text-green-400">✓ Found & Accessible</span>
            ) : (
              <span className="text-yellow-600 dark:text-yellow-400">⚠️ Not found</span>
            )}
          </p>
        </div>
        <div className="glass-card p-4">
          <h3 className="font-bold text-gray-900 dark:text-white mb-2">📍 sitemap.xml</h3>
          <p className="text-sm text-gray-600 dark:text-gray-400">
            {data.backend_exposure.sitemap_info ? (
              <span className="text-green-600 dark:text-green-400">✓ Found & Accessible</span>
            ) : (
              <span className="text-yellow-600 dark:text-yellow-400">⚠️ Not found</span>
            )}
          </p>
        </div>
      </div>
    </div>
  );
}

function EngagementTab({
  data,
  engagementData,
}: {
  data: AnalysisResponse;
  engagementData: Array<{ name: string; value: number }>;
}) {
  return (
    <div className="space-y-6">
      <SectionHeader title="Engagement Proxies" icon="💬" sectionKey="engagement" />
      <div className="glass-card p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
          💬 Engagement Score: {data.engagement_proxies.engagement_score.toFixed(1)}/100
        </h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={engagementData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis />
            <Tooltip content={<CustomChartTooltip />} />
            <Bar dataKey="value" fill="#F59E0B" radius={[8, 8, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <div className="glass-card p-4">
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">🔗 Total Links</p>
          <p className="text-4xl font-black text-brand-500">
            {data.engagement_proxies.total_links}
          </p>
          <p className="text-xs text-gray-500 mt-2">
            Internal: {data.engagement_proxies.internal_links} | External:{' '}
            {data.engagement_proxies.external_links}
          </p>
        </div>

        <div className="glass-card p-4">
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">📸 Media Assets</p>
          <p className="text-4xl font-black text-brand-500">
            {data.engagement_proxies.image_count + data.engagement_proxies.video_count}
          </p>
          <p className="text-xs text-gray-500 mt-2">
            Images: {data.engagement_proxies.image_count} | Videos:{' '}
            {data.engagement_proxies.video_count}
          </p>
        </div>

        <div className="glass-card p-4">
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">🎯 CTA Elements</p>
          <p className="text-4xl font-black text-brand-500">
            {data.engagement_proxies.cta_count}
          </p>
          <p className="text-xs text-gray-500 mt-2">Interactive Elements</p>
        </div>
      </div>

      {/* Link Density */}
      <div className="glass-card p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
          📊 Link Density Analysis
        </h3>
        <div className="space-y-4">
          <div>
            <div className="flex items-center justify-between mb-2">
              <p className="text-sm font-semibold text-gray-700 dark:text-gray-300">
                Link Density
              </p>
              <span className="text-sm font-bold text-brand-500">
                {(data.engagement_proxies.link_density * 100).toFixed(2)}%
              </span>
            </div>
            <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
              <div
                className="h-2 rounded-full bg-gradient-to-r from-blue-500 to-cyan-500"
                style={{ width: `${Math.min(data.engagement_proxies.link_density * 10, 100)}%` }}
              />
            </div>
            <p className="text-xs text-gray-500 mt-1">Optimal: 1-3%</p>
          </div>

          <div>
            <div className="flex items-center justify-between mb-2">
              <p className="text-sm font-semibold text-gray-700 dark:text-gray-300">
                Media-to-Text Ratio
              </p>
              <span className="text-sm font-bold text-brand-500">
                {(data.engagement_proxies.media_to_text_ratio * 100).toFixed(2)}%
              </span>
            </div>
            <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
              <div
                className="h-2 rounded-full bg-gradient-to-r from-pink-500 to-purple-500"
                style={{ width: `${Math.min(data.engagement_proxies.media_to_text_ratio * 50, 100)}%` }}
              />
            </div>
            <p className="text-xs text-gray-500 mt-1">Optimal: 1:4 to 1:8</p>
          </div>
        </div>
      </div>

      {/* Social Links */}
      {data.engagement_proxies.social_links && data.engagement_proxies.social_links.length > 0 && (
        <div className="glass-card p-4">
          <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">
            📱 Social Media Presence
          </h3>
          <div className="flex flex-wrap gap-3">
            {data.engagement_proxies.social_links.map((link, i) => (
              <a
                key={i}
                href={link}
                target="_blank"
                rel="noopener noreferrer"
                className="px-4 py-2 rounded-full bg-gradient-to-r from-brand-500/10 to-brand-500/5 text-brand-600 dark:text-brand-400 text-sm font-medium hover:shadow-lg transition-all"
              >
                {link.includes('facebook') && '👍'}
                {link.includes('twitter') && '𝕏'}
                {link.includes('instagram') && '📸'}
                {link.includes('linkedin') && '💼'}
                {link.includes('youtube') && '🎥'}
                {' '}
                {new URL(link).hostname.replace('www.', '')}
              </a>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

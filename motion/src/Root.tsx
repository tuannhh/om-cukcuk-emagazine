import React from 'react';
import { Composition } from 'remotion';
import { GrowthMap } from './GrowthMap';
import { StoryFilm, STORY_DURATION } from './StoryFilm';

export const Root: React.FC = () => (
  <>
    <Composition id="GrowthMap" component={GrowthMap} durationInFrames={330} fps={30} width={1920} height={1080} defaultProps={{ vertical: false }} />
    <Composition id="GrowthMapVertical" component={GrowthMap} durationInFrames={330} fps={30} width={1080} height={1920} defaultProps={{ vertical: true }} />
    <Composition id="StoryFilm" component={StoryFilm} durationInFrames={STORY_DURATION} fps={30} width={1920} height={1080} />
  </>
);

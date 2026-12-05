// A feed that stays at 60 fps on a mid-range phone. The rules that matter are
// here, not in the styling: fixed row height, memoised rows, images sized to the
// box they render into, and a key that does not change between renders.
import { memo, useCallback } from "react";
import { ActivityIndicator, FlatList, Image, PixelRatio, Text, View } from "react-native";

export type Item = {
  id: string;
  title: string;
  subtitle: string;
  imageUrl: string;
};

const ROW_HEIGHT = 96;
const GUTTER = 12;

// Never size an image from the remote file: it decodes at full resolution and
// the row re-layouts when it arrives. Ask for the pixels you will draw.
function imageUrl(url: string, widthDp: number): string {
  const px = Math.round(widthDp * PixelRatio.get());
  return `${url}?w=${px}&q=70`;
}

const Row = memo(function Row({ item }: { item: Item }) {
  return (
    <View style={{ height: ROW_HEIGHT, flexDirection: "row", alignItems: "center", paddingHorizontal: GUTTER }}>
      <Image source={{ uri: imageUrl(item.imageUrl, 72) }} style={{ width: 72, height: 72, borderRadius: 8 }} />
      <View style={{ marginLeft: GUTTER, flex: 1 }}>
        <Text numberOfLines={1} style={{ fontWeight: "600" }}>{item.title}</Text>
        <Text numberOfLines={2} style={{ opacity: 0.7 }}>{item.subtitle}</Text>
      </View>
    </View>
  );
});

export function FeedList({ items, loading }: { items: Item[]; loading: boolean }) {
  const keyExtractor = useCallback((item: Item) => item.id, []);
  const getItemLayout = useCallback(
    (_: ArrayLike<Item> | null | undefined, index: number) => ({
      length: ROW_HEIGHT,
      offset: ROW_HEIGHT * index,
      index,
    }),
    [],
  );
  return (
    <FlatList
      data={items}
      renderItem={({ item }: { item: Item }) => <Row item={item} />}
      keyExtractor={keyExtractor}
      getItemLayout={getItemLayout}
      initialNumToRender={12}
      maxToRenderPerBatch={12}
      windowSize={9}
      removeClippedSubviews
      ListEmptyComponent={loading ? <ActivityIndicator /> : <Text>Nothing here yet.</Text>}
    />
  );
}
